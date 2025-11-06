#!/usr/bin/env python3
"""
多模型文档生成脚本 - 支持混元、DeepSeek、OpenAI
使用方法: 
python script.py <项目名> <原始文档路径> [--model MODEL_TYPE]
python script.py infinity_valley docs/infinity_valley.pdf --model deepseek
"""
import os
import re
import sys
import json
import time
import requests
from datetime import datetime
from pathlib import Path

class DocumentAutoGenerator:
    def __init__(self, model_type="hunyuan"):
        self.base_dir = 'claude_output'
        self.examples_dir = 'examples'
        self.templates_dir = 'templates'
        self.model_type = model_type
        
        # ==================== API密钥配置区 ====================
        # 在下面三个部分中填入你的API密钥
        
        # 1. 腾讯混元配置
        self.hunyuan_config = {
            "secret_id": "HUNYUAN_ID",  # <-- 在这里输入混元SecretId
            "secret_key": "HUNYUAN_KEY",  # <-- 在这里输入混元SecretKey
            "region": "ap-guangzhou",
            "model": "hunyuan-pro"
        }
        
        # 2. DeepSeek配置
        self.deepseek_config = {
            "api_key": "DEEPSEEK_ID",  # <-- 在这里输入DeepSeek API Key
            "api_url": "https://api.deepseek.com/v1/chat/completions",
            "model": "deepseek-chat"
        }
        
        # 3. OpenAI配置（或兼容接口）
        self.openai_config = {
            "api_key": "OPENAI_API_KEY",  # <-- 在这里输入OpenAI API Key
            "api_url": "https://api.openai.com/v1/chat/completions",  # 可改为本地模型地址
            "model": "gpt-4"  # 可改为 gpt-3.5-turbo 或其他模型
        }
        # ========================================================
        
        print(f"初始化模型类型: {model_type}")
    
    def test_api_connection(self):
        """测试当前选择的API连接"""
        print("\n" + "="*60)
        print(f"测试 {self.model_type} API连接...")
        print("="*60)
        
        if self.model_type == "hunyuan":
            return self.test_hunyuan_connection()
        elif self.model_type == "deepseek":
            return self.test_deepseek_connection()
        elif self.model_type == "openai":
            return self.test_openai_connection()
        else:
            print(f"❌ 不支持的模型类型: {self.model_type}")
            return False
    
    def test_hunyuan_connection(self):
        """测试混元API连接"""
        try:
            # 检查SDK
            try:
                import tencentcloud
                print(f"✓ 腾讯云SDK已安装")
            except ImportError:
                print("❌ SDK未安装，请运行: pip install tencentcloud-sdk-python")
                return False
            
            # 检查密钥
            if self.hunyuan_config["secret_id"] == "YOUR_HUNYUAN_SECRET_ID":
                print("❌ 请先配置混元API密钥")
                return False
            
            from tencentcloud.common import credential
            from tencentcloud.hunyuan.v20230901 import hunyuan_client, models
            
            cred = credential.Credential(
                self.hunyuan_config["secret_id"].strip(),
                self.hunyuan_config["secret_key"].strip()
            )
            client = hunyuan_client.HunyuanClient(cred, self.hunyuan_config["region"])
            
            req = models.ChatCompletionsRequest()
            req.Model = "hunyuan-lite"
            req.Messages = [{"Role": "user", "Content": "测试"}]
            
            resp = client.ChatCompletions(req)
            print("✓ 混元API连接成功")
            return True
            
        except Exception as e:
            print(f"❌ 混元API连接失败: {e}")
            return False
    
    def test_deepseek_connection(self):
        """测试DeepSeek API连接"""
        if self.deepseek_config["api_key"] == "YOUR_DEEPSEEK_API_KEY":
            print("❌ 请先配置DeepSeek API密钥")
            return False
        
        try:
            headers = {
                "Authorization": f"Bearer {self.deepseek_config['api_key']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.deepseek_config["model"],
                "messages": [{"role": "user", "content": "test"}],
                "max_tokens": 10
            }
            
            response = requests.post(
                self.deepseek_config["api_url"],
                headers=headers,
                json=data,
                timeout=10
            )
            
            if response.status_code == 200:
                print("✓ DeepSeek API连接成功")
                return True
            else:
                print(f"❌ DeepSeek API返回错误: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ DeepSeek API连接失败: {e}")
            return False
    
    def test_openai_connection(self):
        """测试OpenAI API连接"""
        if self.openai_config["api_key"] == "YOUR_OPENAI_API_KEY":
            print("❌ 请先配置OpenAI API密钥")
            return False
        
        try:
            headers = {
                "Authorization": f"Bearer {self.openai_config['api_key']}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.openai_config["model"],
                "messages": [{"role": "user", "content": "test"}],
                "max_tokens": 10
            }
            
            response = requests.post(
                self.openai_config["api_url"],
                headers=headers,
                json=data,
                timeout=10
            )
            
            if response.status_code == 200:
                print("✓ OpenAI API连接成功")
                return True
            else:
                print(f"❌ OpenAI API返回错误: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ OpenAI API连接失败: {e}")
            return False
    
    def call_api(self, prompt):
        """统一的API调用接口"""
        if self.model_type == "hunyuan":
            return self.call_hunyuan_api(prompt)
        elif self.model_type == "deepseek":
            return self.call_deepseek_api(prompt)
        elif self.model_type == "openai":
            return self.call_openai_api(prompt)
        else:
            print(f"❌ 不支持的模型类型: {self.model_type}")
            return None
    
    def call_hunyuan_api(self, prompt):
        """调用腾讯混元API"""
        try:
            from tencentcloud.common import credential
            from tencentcloud.common.profile.client_profile import ClientProfile
            from tencentcloud.common.profile.http_profile import HttpProfile
            from tencentcloud.hunyuan.v20230901 import hunyuan_client, models
            
            # 配置HTTP超时
            httpProfile = HttpProfile()
            httpProfile.timeout = 120  # 增加到120秒
            
            clientProfile = ClientProfile()
            clientProfile.httpProfile = httpProfile
            
            cred = credential.Credential(
                self.hunyuan_config["secret_id"].strip(),
                self.hunyuan_config["secret_key"].strip()
            )
            
            client = hunyuan_client.HunyuanClient(
                cred, 
                self.hunyuan_config["region"],
                clientProfile  # 使用配置的profile
            )
            
            req = models.ChatCompletionsRequest()
            req.Model = self.hunyuan_config["model"]
            req.Messages = [{"Role": "user", "Content": prompt}]
            req.Temperature = 0.3
            
            print("  正在调用混元API...")
            resp = client.ChatCompletions(req)
            print("  ✓ 混元API调用成功")
            return resp.Choices[0].Message.Content
            
        except Exception as e:
            print(f"❌ 混元API调用失败: {e}")
            return None
    
    def call_deepseek_api(self, prompt):
        """调用DeepSeek API"""
        headers = {
            "Authorization": f"Bearer {self.deepseek_config['api_key']}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.deepseek_config["model"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": 8192,
            "stream": False
        }
        
        try:
            print("  正在调用DeepSeek API...")
            print(f"  API Key前8位: {self.deepseek_config['api_key'][:8]}...")
            print(f"  Prompt长度: {len(prompt)}")
            
            response = requests.post(
                self.deepseek_config["api_url"],
                headers=headers,
                json=data,
                timeout=120
            )
            
            # 打印详细错误
            if response.status_code != 200:
                print(f"  状态码: {response.status_code}")
                print(f"  错误信息: {response.text}")
            
            response.raise_for_status()
            
            result = response.json()
            content = result['choices'][0]['message']['content']
            print("  ✓ DeepSeek API调用成功")
            return content
            
        except Exception as e:
            print(f"❌ DeepSeek API调用失败: {e}")
            return None
    
    def call_openai_api(self, prompt):
        """调用OpenAI API（或兼容接口）"""
        headers = {
            "Authorization": f"Bearer {self.openai_config['api_key']}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.openai_config["model"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": 8000
        }
        
        try:
            print("  正在调用OpenAI API...")
            response = requests.post(
                self.openai_config["api_url"],
                headers=headers,
                json=data,
                timeout=120
            )
            response.raise_for_status()
            
            result = response.json()
            content = result['choices'][0]['message']['content']
            print("  ✓ OpenAI API调用成功")
            return content
            
        except requests.exceptions.Timeout:
            print("❌ OpenAI API调用超时")
            return None
        except Exception as e:
            print(f"❌ OpenAI API调用失败: {e}")
            if hasattr(e, 'response') and e.response:
                print(f"   错误详情: {e.response.text}")
            return None
    
    def detect_encoding(self, file_path):
        """检测文件编码"""
        try:
            import chardet
            with open(file_path, 'rb') as f:
                raw_data = f.read()
                result = chardet.detect(raw_data)
                return result['encoding']
        except ImportError:
            return None
        except Exception as e:
            print(f"  编码检测失败: {e}")
            return None
    
    def read_file_with_encoding(self, file_path):
        """智能读取文件"""
        encoding = self.detect_encoding(file_path)
        if encoding:
            print(f"  检测到编码: {encoding}")
        
        encodings_to_try = []
        if encoding:
            encodings_to_try.append(encoding)
        encodings_to_try.extend(['utf-8', 'gbk', 'gb2312', 'gb18030'])
        
        for enc in encodings_to_try:
            try:
                with open(file_path, 'r', encoding=enc) as f:
                    content = f.read()
                    print(f"  ✓ 成功使用编码: {enc}")
                    return content
            except (UnicodeDecodeError, LookupError):
                continue
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def read_pdf(self, pdf_path):
        """读取PDF文件"""
        try:
            import PyPDF2
            print("  使用PyPDF2读取PDF...")
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                total_pages = len(pdf_reader.pages)
                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text()
                    print(f"    已读取第 {page_num + 1}/{total_pages} 页")
                return text
        except ImportError:
            print("❌ 需要安装PyPDF2: pip install PyPDF2")
            return None
        except Exception as e:
            print(f"❌ PDF读取失败: {e}")
            return None
    
    def load_examples(self):
        """加载示例文档"""
        examples = {}
        for filename in ['intro.md', 'env.md', 'agent.md']:
            example_path = Path(self.examples_dir) / filename
            if example_path.exists():
                content = self.read_file_with_encoding(str(example_path))
                examples[filename] = content
                print(f"✓ 加载示例: {filename}")
            else:
                examples[filename] = ""
        return examples
    
    def prepare_prompt(self, raw_doc_content, project_name):
        """准备详细的prompt - 修复版"""
        # DeepSeek的实际限制
        if self.model_type == "deepseek":
            max_total_len = 30000  # DeepSeek支持更长
            example_len = 1500     # 示例可以短一些
        else:
            max_total_len = 10000
            example_len = 1000
        
        # 加载示例
        examples = self.load_examples()
        
        # 计算各部分长度
        prompt_framework = 2000  # 框架文字
        examples_total = example_len * 3  # 三个示例
        available_for_doc = max_total_len - prompt_framework - examples_total
        
        # 确保文档不要太短
        if len(raw_doc_content) > available_for_doc:
            print(f"  文档截取到 {available_for_doc} 字符")
            raw_doc_content = raw_doc_content[:available_for_doc]
        
        # 截取示例
        intro_ex = examples.get('intro.md', '')[:example_len] if examples.get('intro.md') else ''
        env_ex = examples.get('env.md', '')[:example_len] if examples.get('env.md') else ''
        agent_ex = examples.get('agent.md', '')[:example_len] if examples.get('agent.md') else ''
        
        prompt = f"""你是技术文档生成专家。根据原始文档生成三个markdown文件。

    原始文档内容：
    {raw_doc_content}

    示例格式参考：
    intro.md示例（部分）：
    {intro_ex[:500]}...

    env.md示例（部分）：
    {env_ex[:500]}...

    agent.md示例（部分）：
    {agent_ex[:500]}...

    请生成完整的三个文件，格式如下：

    === intro.md 开始 ===
    [完整的intro.md内容]
    === intro.md 结束 ===

    === env.md 开始 ===
    [完整的env.md内容]
    === env.md 结束 ===

    === agent.md 开始 ===
    [完整的agent.md内容]
    === agent.md 结束 ==="""
        
        print(f"  最终Prompt长度: {len(prompt)}")
        return prompt
    def get_next_folder_number(self):
        """获取下一个文件夹编号"""
        if not os.path.exists(self.base_dir):
            os.makedirs(self.base_dir)
            return 1
        
        existing_numbers = []
        for item in os.listdir(self.base_dir):
            item_path = os.path.join(self.base_dir, item)
            if os.path.isdir(item_path) and item.isdigit():
                existing_numbers.append(int(item))
        
        return max(existing_numbers) + 1 if existing_numbers else 1
    
    def split_and_save(self, content, project_name):
        """分割并保存文档"""
        folder_number = self.get_next_folder_number()
        output_dir = os.path.join(self.base_dir, str(folder_number))
        os.makedirs(output_dir, exist_ok=True)
        
        print(f"\n保存到目录: {output_dir}")
        
        files_to_extract = ['intro.md', 'env.md', 'agent.md']
        extracted_count = 0
        
        for filename in files_to_extract:
            pattern = rf'===\s*{re.escape(filename)}\s*开始\s*===\n(.*?)\n===\s*{re.escape(filename)}\s*结束\s*==='
            match = re.search(pattern, content, re.DOTALL)
            
            if match:
                file_content = match.group(1).strip()
                output_path = os.path.join(output_dir, filename)
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(file_content)
                print(f"  ✓ 已保存: {filename}")
                extracted_count += 1
            else:
                print(f"  ⚠ 未找到: {filename}")
        
        # 保存元信息
        meta_info = {
            'project_name': project_name,
            'model_used': self.model_type,
            'generated_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'folder_number': folder_number,
            'files_generated': extracted_count
        }
        
        meta_path = os.path.join(output_dir, 'meta.json')
        with open(meta_path, 'w', encoding='utf-8') as f:
            json.dump(meta_info, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ 生成完成！共生成 {extracted_count} 个文件")
        print(f"📁 输出目录: {output_dir}")
        
        return output_dir
    
    def generate(self, project_name, raw_doc_path):
        """主生成流程"""
        # 测试API连接
        if not self.test_api_connection():
            print(f"\n❌ {self.model_type} API连接测试失败")
            return False
        
        print(f"\n{'='*60}")
        print(f"项目名称: {project_name}")
        print(f"原始文档: {raw_doc_path}")
        print(f"使用模型: {self.model_type}")
        print(f"{'='*60}\n")
        
        # 1. 读取原始文档
        print("步骤1: 读取原始文档...")
        if not os.path.exists(raw_doc_path):
            print(f"❌ 文档不存在: {raw_doc_path}")
            return False
        
        if raw_doc_path.lower().endswith('.pdf'):
            raw_doc_content = self.read_pdf(raw_doc_path)
            if not raw_doc_content:
                return False
        else:
            raw_doc_content = self.read_file_with_encoding(raw_doc_path)
        
        print(f"  文档长度: {len(raw_doc_content)} 字符\n")
        
        # 2. 准备prompt
        print("步骤2: 准备提示词...")
        prompt = self.prepare_prompt(raw_doc_content, project_name)
        print(f"  Prompt长度: {len(prompt)} 字符\n")
        
        # 3. 调用API
        print(f"步骤3: 调用{self.model_type} API...")
        response = self.call_api(prompt)
        
        if not response:
            print(f"❌ {self.model_type} API调用失败")
            return False
        
        print(f"  响应长度: {len(response)} 字符\n")
        
        # 4. 分割并保存
        print("步骤4: 分割并保存文档...")
        output_dir = self.split_and_save(response, project_name)
        
        return output_dir

def main():
    """主函数"""
    # 检查参数
    if len(sys.argv) < 3:
        print("\n使用方法:")
        print("  python auto_generate.py <项目名> <原始文档路径> [--model MODEL]")
        print("\n示例:")
        print("  python auto_generate.py infinity_valley docs/infinity_valley.pdf")
        print("  python auto_generate.py infinity_valley docs/infinity_valley.pdf --model deepseek")
        print("  python auto_generate.py infinity_valley docs/infinity_valley.pdf --model openai")
        print("\n可用模型: hunyuan, deepseek, openai")
        print("\n测试API连接:")
        print("  python auto_generate.py --test hunyuan")
        print("  python auto_generate.py --test deepseek")
        print("  python auto_generate.py --test openai")
        
        # 测试模式
        if len(sys.argv) == 3 and sys.argv[1] == '--test':
            model = sys.argv[2]
            generator = DocumentAutoGenerator(model_type=model)
            generator.test_api_connection()
            sys.exit(0)
        
        sys.exit(1)
    
    project_name = sys.argv[1]
    raw_doc_path = sys.argv[2]
    
    # 解析模型参数
    model_type = "hunyuan"  # 默认使用混元
    if len(sys.argv) >= 5 and sys.argv[3] == '--model':
        model_type = sys.argv[4]
    
    # 验证模型类型
    if model_type not in ['hunyuan', 'deepseek', 'openai']:
        print(f"❌ 不支持的模型: {model_type}")
        print("可用模型: hunyuan, deepseek, openai")
        sys.exit(1)
    
    generator = DocumentAutoGenerator(model_type=model_type)
    
    # 检查API密钥配置
    if model_type == "hunyuan" and generator.hunyuan_config["secret_id"] == "YOUR_HUNYUAN_SECRET_ID":
        print("\n❌ 请先在脚本第28-29行配置混元API密钥")
        sys.exit(1)
    elif model_type == "deepseek" and generator.deepseek_config["api_key"] == "YOUR_DEEPSEEK_API_KEY":
        print("\n❌ 请先在脚本第35行配置DeepSeek API密钥")
        sys.exit(1)
    elif model_type == "openai" and generator.openai_config["api_key"] == "YOUR_OPENAI_API_KEY":
        print("\n❌ 请先在脚本第42行配置OpenAI API密钥")
        sys.exit(1)
    
    result = generator.generate(project_name, raw_doc_path)
    
    if result:
        print(f"\n🎉 文档生成成功！")
        print(f"使用模型: {model_type}")
        print(f"输出目录: {result}")
    else:
        print(f"\n❌ 文档生成失败")
        sys.exit(1)

if __name__ == "__main__":
    main()