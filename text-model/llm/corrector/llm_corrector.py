import os
import torch
from peft import PeftModel
from transformers import (
    GenerationConfig,
    AutoTokenizer,
    AutoModelForCausalLM,
)
from llm.utils.prompter import CGECPrompter
from typing import Optional
from llm.src.models.modeling_baichuan_copy import BaichuanForCausalLMWithCopy


class LLMCorrector():
    def __init__(
        self,
        base_model: str,
        lora_weights: str = "",
        prompt_template: str = "llm/templates/baichuan_prompt.json",
        load_8bit: bool = False,
        copy: bool = False,
        num_beams: int = 2,
        max_new_tokens: int = 512,
        temperature: float = 0.7,
        top_p: float = 0.8,
        repetition_penalty: float = 1.0,
    ):
        """初始化纠错模型

        Args:
            base_model: 基模型路径
            lora_weights: LoRA权重路径（可选）
            prompt_template: 提示模板路径
            load_8bit: 是否8bit量化加载
            copy: 是否使用复制机制
            num_beams: beam search参数
            max_new_tokens: 最大生成token数
            temperature: 温度参数
            top_p: 核心采样概率
            repetition_penalty: 重复惩罚系数
        """
        # 初始化prompter
        self.prompter = CGECPrompter(prompt_template)

        # 加载tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(
            base_model, trust_remote_code=True, padding_side="left", use_fast=False
        )

        # 处理特殊token设置
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            # Qwen模型特殊处理
            if self.tokenizer.__class__.__name__ == "QWenTokenizer":
                self.tokenizer.pad_token_id = self.tokenizer.eod_id
                self.tokenizer.eos_token_id = self.tokenizer.eod_id
                self.tokenizer.bos_token = ""

        # 确定计算精度
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16

        # 模型加载配置
        model_kwargs = {
            "low_cpu_mem_usage": True,
            "torch_dtype": dtype,
            "device_map": {"": 0},
            "trust_remote_code": True,
        }

        # 选择模型类
        model_cls = BaichuanForCausalLMWithCopy if copy else AutoModelForCausalLM

        # 加载基模型
        self.model = model_cls.from_pretrained(
            base_model, load_in_8bit=load_8bit, **model_kwargs
        )
        self.model.config.use_cache = True

        # 加载LoRA适配器
        if lora_weights:
            self.model = PeftModel.from_pretrained(
                self.model, lora_weights, torch_dtype=dtype
            )

        # 精度优化
        if not load_8bit:
            self.model.half()

        # 设置评估模式
        self.model.eval()

        # 生成配置
        self.generation_config = GenerationConfig(
            num_beams=num_beams,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            top_p=top_p,
            repetition_penalty=repetition_penalty,
            pad_token_id=self.tokenizer.pad_token_id,
            eos_token_id=self.tokenizer.eos_token_id,
        )

    # def get_prompt(self, input_str: str) -> str:
    #     """获取纠错prompt

    #     Args:
    #         input_str: 需要纠错的输入文本

    #     Returns:
    #         纠错prompt
    #     """
    #     prompt = """中文语法纠错任务：将一段中文句子进行修正，如果句子没有明显语病则返回原句。

    #     下面是一些范例:

    #     学生大概做飞机去北京。 -> 学生大概坐飞机去北京。\n
    #     我觉得他很大胆，他不去外国。他觉得如果要改转变中国，所以就要从中国做的研究。  -> 我觉得他很大胆，他不去外国。他觉得如果要改变中国，就要在中国做研究。\n
    #     吸烟者反对这样的措施。 -> 吸烟者反对这样的措施。\n

    #     请对下述句子进行修正。返回你修改后的句子，无需其它说明和解释。

    #     xxxxxx ->

    #     """
    #     return prompt.replace("xxxxxx", input_str)

    def get_result(self, input_str: str) -> str:
        """获取纠错结果

        Args:
            input_str: 需要纠错的输入文本

        Returns:
            纠错后的文本
        """
        # 生成prompt
        prompt = self.prompter.generate_prompt(
            source=input_str,
            bos_token=self.tokenizer.bos_token
        )

        # 编码输入
        inputs = self.tokenizer(
            prompt, return_tensors="pt", padding=True, add_special_tokens=False
        ).to(self.model.device)

        # 模型推理
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs, generation_config=self.generation_config
            )

        # 解码输出
        decoded = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        # 提取响应并后处理
        response = self.prompter.get_response(decoded)
        return response.replace(" ", "")


# 使用示例
if __name__ == "__main__":
    import os
    
    # 使用绝对路径
    base_dir = "/root/autodl-tmp/Alirector-main"
    
    # 初始化纠错器
    corrector = LLMCorrector(
        base_model=os.path.join(base_dir, "baichuan/Baichuan2-7B-Base"),
        lora_weights=os.path.join(base_dir, "llm/save_model"),
        num_beams=2,
        max_new_tokens=128,
    )

    # 执行纠错
    test_str = "今天天气真很好。"
    result = corrector.get_result(test_str)
    print(f"纠错结果: {result}")
