"""
Report Generation Module
Generates comprehensive reports from forensic analysis results
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
import html


class ReportGenerator:
    """Generates reports in various formats from analysis results"""
    
    def __init__(self):
        self.supported_formats = ['json', 'html', 'pdf']
        self.template_dir = Path(__file__).parent / 'templates'
    
    def generate(
        self, 
        results: Dict[str, Any], 
        output_dir: Path, 
        format: str = 'html',
        filename: Optional[str] = None
    ) -> Path:
        """
        Generate a report from analysis results
        
        Args:
            results: Analysis results dictionary
            output_dir: Directory to save the report
            format: Report format ('json', 'html', 'pdf')
            filename: Custom filename (optional)
            
        Returns:
            Path to the generated report file
        """
        if format not in self.supported_formats:
            raise ValueError(f"Unsupported format: {format}. Supported: {self.supported_formats}")
        
        # Ensure output directory exists
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"sonar_report_{timestamp}.{format}"
        
        output_path = output_dir / filename
        
        # Generate report based on format
        if format == 'json':
            return self._generate_json_report(results, output_path)
        elif format == 'html':
            return self._generate_html_report(results, output_path)
        elif format == 'pdf':
            return self._generate_pdf_report(results, output_path)
    
    def _generate_json_report(self, results: Dict[str, Any], output_path: Path) -> Path:
        """Generate JSON format report"""
        report_data = {
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'sonar_version': '0.1.0',
                'report_format': 'json'
            },
            'analysis_results': results
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        return output_path
    
    def _generate_html_report(self, results: Dict[str, Any], output_path: Path) -> Path:
        """Generate HTML format report"""
        html_content = self._create_html_report(results)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return output_path
    
    def _generate_pdf_report(self, results: Dict[str, Any], output_path: Path) -> Path:
        """Generate PDF format report (placeholder)"""
        # In a real implementation, this would use libraries like:
        # - reportlab for PDF generation
        # - weasyprint for HTML to PDF conversion
        # - matplotlib for charts and graphs
        
        # For now, generate HTML and save as .pdf extension
        html_content = self._create_html_report(results)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"Note: PDF generation not fully implemented. HTML content saved to {output_path}")
        return output_path
    
    def _create_html_report(self, results: Dict[str, Any]) -> str:
        """Create HTML report content"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SONAR Forensic Analysis Report</title>
        <style>
            {self._get_css_styles()}
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>SONAR Forensic Analysis Report</h1>
                <p class="timestamp">Generated: {timestamp}</p>
            </header>
        
            <main>
                {self._generate_summary_section(results)}
                {self._generate_steganography_section(results.get('steganography', {}))}
                {self._generate_deepfake_section(results.get('deepfake', {}))}
                {self._generate_network_section(results.get('network', {}))}
                {self._generate_technical_details_section(results)}
            </main>
        
            <footer>
                <p>SONAR Digital Forensics Toolkit v0.1.0</p>
            </footer>
        </div>
    </body>
    </html>
"""
        return html_template
    
    def _get_css_styles(self) -> str:
        """Get CSS styles for HTML report"""
        return """
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 3px solid #007acc;
        }
        
        h1 {
            color: #007acc;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .timestamp {
            color: #666;
            font-style: italic;
        }
        
        .section {
            margin: 30px 0;
            padding: 20px;
            border: 1px solid #ddd;
            border-radius: 8px;
            background-color: #fafafa;
        }
        
        .section h2 {
            color: #007acc;
            border-bottom: 2px solid #007acc;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }
        
        .metric {
            display: inline-block;
            margin: 10px;
            padding: 15px;
            background-color: white;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            min-width: 150px;
            text-align: center;
        }
        
        .metric-label {
            font-weight: bold;
            color: #555;
        }
        
        .metric-value {
            font-size: 1.5em;
            color: #007acc;
            font-weight: bold;
        }
        
        .risk-high {
            color: #d32f2f;
            background-color: #ffebee;
        }
        
        .risk-medium {
            color: #f57c00;
            background-color: #fff3e0;
        }
        
        .risk-low {
            color: #388e3c;
            background-color: #e8f5e8;
        }
        
        .indicators {
            list-style-type: none;
        }
        
        .indicators li {
            padding: 5px 10px;
            margin: 5px 0;
            background-color: #fff3cd;
            border: 1px solid #ffeeba;
            border-radius: 4px;
        }
        
        .technical-details {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        
        .code {
            font-family: 'Courier New', monospace;
            background-color: #f4f4f4;
            padding: 2px 4px;
            border-radius: 3px;
        }
        
        footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #666;
        }
        """
    
    def _generate_summary_section(self, results: Dict[str, Any]) -> str:
        """Generate executive summary section"""
        stego_results = results.get('steganography', {})
        deepfake_results = results.get('deepfake', {})
        
        stego_score = stego_results.get('confidence_score', 0)
        deepfake_prob = deepfake_results.get('deepfake_probability', 0)
        
        # Determine overall risk level
        max_risk = max(stego_score, deepfake_prob)
        if max_risk > 0.7:
            risk_class = "risk-high"
            risk_level = "HIGH"
        elif max_risk > 0.3:
            risk_class = "risk-medium"
            risk_level = "MEDIUM"
        else:
            risk_class = "risk-low"
            risk_level = "LOW"
        
        return f"""
        <section class="section">
            <h2>📊 Executive Summary</h2>
            <div class="metrics">
                <div class="metric {risk_class}">
                    <div class="metric-label">Overall Risk</div>
                    <div class="metric-value">{risk_level}</div>
                </div>
                <div class="metric">
                    <div class="metric-label">Steganography Confidence</div>
                    <div class="metric-value">{stego_score:.1%}</div>
                </div>
                <div class="metric">
                    <div class="metric-label">Deepfake Probability</div>
                    <div class="metric-value">{deepfake_prob:.1%}</div>
                </div>
            </div>
        </section>
        """
    
    def _generate_steganography_section(self, stego_results: Dict[str, Any]) -> str:
        """Generate steganography analysis section"""
        if not stego_results:
            return ""
        
        file_path = stego_results.get('file_path', 'N/A')
        confidence = stego_results.get('confidence_score', 0)
        indicators = stego_results.get('suspicious_indicators', [])
        methods = stego_results.get('analysis_methods', [])
        
        indicators_html = ""
        if indicators:
            indicators_list = "".join([f"<li>{html.escape(indicator)}</li>" for indicator in indicators])
            indicators_html = f"<ul class='indicators'>{indicators_list}</ul>"
        
        methods_html = ", ".join([f"<span class='code'>{method}</span>" for method in methods])
        
        return f"""
        <section class="section">
            <h2>🕵️ Steganography Analysis</h2>
            <div class="technical-details">
                <p><strong>File:</strong> <span class="code">{html.escape(file_path)}</span></p>
                <p><strong>Confidence Score:</strong> {confidence:.1%}</p>
                <p><strong>Analysis Methods:</strong> {methods_html}</p>
                
                <h3>Suspicious Indicators</h3>
                {indicators_html if indicators else "<p>No suspicious indicators detected.</p>"}
            </div>
        </section>
        """
    
    def _generate_deepfake_section(self, deepfake_results: Dict[str, Any]) -> str:
        """Generate deepfake analysis section"""
        if not deepfake_results:
            return ""
        
        file_path = deepfake_results.get('file_path', 'N/A')
        probability = deepfake_results.get('deepfake_probability', 0)
        indicators = deepfake_results.get('manipulation_indicators', [])
        model_predictions = deepfake_results.get('model_predictions', {})
        
        indicators_html = ""
        if indicators:
            indicators_list = "".join([f"<li>{html.escape(indicator)}</li>" for indicator in indicators])
            indicators_html = f"<ul class='indicators'>{indicators_list}</ul>"
        
        models_html = ""
        for model, prediction in model_predictions.items():
            if isinstance(prediction, dict) and 'probability' in prediction:
                prob = prediction['probability']
                conf = prediction.get('confidence', 0)
                models_html += f"<p><strong>{model}:</strong> {prob:.1%} (confidence: {conf:.1%})</p>"
        
        return f"""
        <section class="section">
            <h2>🎭 Deepfake Analysis</h2>
            <div class="technical-details">
                <p><strong>File:</strong> <span class="code">{html.escape(file_path)}</span></p>
                <p><strong>Deepfake Probability:</strong> {probability:.1%}</p>
                
                <h3>Model Predictions</h3>
                {models_html if models_html else "<p>No model predictions available.</p>"}
                
                <h3>Manipulation Indicators</h3>
                {indicators_html if indicators else "<p>No manipulation indicators detected.</p>"}
            </div>
        </section>
        """
    
    def _generate_technical_details_section(self, results: Dict[str, Any]) -> str:
        """Generate technical details section"""
        json_data = json.dumps(results, indent=2)
        
        return f"""
        <section class="section">
                <h2>Technical Details</h2>
            <details>
                <summary>Raw Analysis Data (JSON)</summary>
                <pre class="technical-details"><code>{html.escape(json_data)}</code></pre>
            </details>
        </section>
        """
    
        def _generate_network_section(self, net_results: Dict[str, Any]) -> str:
            """Generate network forensics section if data exists"""
            if not net_results:
                return ""

            summary = net_results.get('summary', {})
            flows = net_results.get('flows', [])
            dns = net_results.get('dns', [])
            http = net_results.get('http', [])
            indicators = net_results.get('indicators', [])

            # Build flows table (limit to first 20 for brevity)
            rows = []
            for f in flows[:20]:
                rows.append(
                    f"<tr><td>{html.escape(str(f.get('src', '')))}</td>"
                    f"<td>{html.escape(str(f.get('sport', '')))}</td>"
                    f"<td>{html.escape(str(f.get('dst', '')))}</td>"
                    f"<td>{html.escape(str(f.get('dport', '')))}</td>"
                    f"<td>{html.escape(str(f.get('proto', '')))}</td>"
                    f"<td>{html.escape(str(f.get('packets', '')))}</td>"
                    f"<td>{html.escape(str(f.get('bytes', '')))}</td></tr>"
                )

            ind_html = ""
            if indicators:
                ind_html = "<ul class='indicators'>" + "".join(
                    f"<li>{html.escape(i)}</li>" for i in indicators
                ) + "</ul>"

            dns_html = ""
            if dns:
                dns_html = "<ul>" + "".join(
                    f"<li>{html.escape(str(d.get('query')))} (rcode: {html.escape(str(d.get('rcode')))} )</li>" for d in dns[:20]
                ) + "</ul>"

            http_html = ""
            if http:
                http_html = "<ul>" + "".join(
                    f"<li>{html.escape(str(h.get('method')))} {html.escape(str(h.get('host')))}{html.escape(str(h.get('uri')))}</li>" for h in http[:20]
                ) + "</ul>"

            return f"""
            <section class="section">
                <h2>Network Forensics</h2>
                <div class="metrics">
                    <div class="metric">
                        <div class="metric-label">Packets</div>
                        <div class="metric-value">{summary.get('packets', 0)}</div>
                    </div>
                    <div class="metric">
                        <div class="metric-label">Flows</div>
                        <div class="metric-value">{summary.get('flows', 0)}</div>
                    </div>
                    <div class="metric">
                        <div class="metric-label">DNS Queries</div>
                        <div class="metric-value">{summary.get('dns_queries', 0)}</div>
                    </div>
                    <div class="metric">
                        <div class="metric-label">HTTP Messages</div>
                        <div class="metric-value">{summary.get('http_messages', 0)}</div>
                    </div>
                    <div class="metric">
                        <div class="metric-label">Engine</div>
                        <div class="metric-value">{html.escape(str(summary.get('engine', '')))}</div>
                    </div>
                </div>

                <h3>Suspicious Indicators</h3>
                {ind_html if indicators else '<p>No indicators identified.</p>'}

                <h3>Top Flows</h3>
                <div class="technical-details">
                    <table>
                        <thead>
                            <tr>
                                <th>Src</th><th>Src Port</th><th>Dst</th><th>Dst Port</th><th>Proto</th><th>Packets</th><th>Bytes</th>
                            </tr>
                        </thead>
                        <tbody>
                            {''.join(rows)}
                        </tbody>
                    </table>
                </div>

                <h3>Recent DNS</h3>
                {dns_html if dns else '<p>No DNS traffic found.</p>'}

                <h3>Recent HTTP</h3>
                {http_html if http else '<p>No HTTP traffic found.</p>'}
            </section>
            """