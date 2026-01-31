from typing import List, Dict, Any
from models.domain import AgentExecutionRecord

class SynthesisEngine:
    def synthesize(self, execution_records: List[AgentExecutionRecord]) -> str:
        # Check if we have UI and Content components
        ui_record = next((r for r in execution_records if r.agent_name == "ui_agent"), None)
        content_record = next((r for r in execution_records if r.agent_name == "content_agent"), None)
        
        if ui_record and content_record:
            return self._merge_ui_and_content(ui_record.output, content_record.output)
        
        # Fallback: Just join outputs
        return "\n\n---\n\n".join([str(r.output) for r in execution_records])

    def _merge_ui_and_content(self, html: str, content_json_str: str) -> str:
        # Simple string replacement for demo purposes
        # In a real system, use BeautifulSoup to inject content into IDs
        
        # Note: Content might be JSON string or raw text depending on model behavior
        final_html = html
        try:
            import json
            # Heuristic to find JSON in content response
            start = content_json_str.find('{')
            end = content_json_str.rfind('}') + 1
            if start != -1 and end != -1:
               content_data = json.loads(content_json_str[start:end])
               
               for key, value in content_data.items():
                   placeholder = f"{{{{{key}}}}}" # {{key}}
                   final_html = final_html.replace(placeholder, str(value))
                   # Also try standard placeholders
                   final_html = final_html.replace(f"[PLACEHOLDER: {key.upper()}]", str(value))

        except Exception as e:
            print(f"Synthesis warning: Could not parse content JSON: {e}")
            
        return final_html
