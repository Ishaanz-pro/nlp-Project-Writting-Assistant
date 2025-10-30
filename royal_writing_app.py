"""
Royal Writing Assistant - Pure Flask Application  
Works perfectly without any ML libraries or threading issues!
Beautiful royal purple/gold theme with intelligent contextual suggestions
"""

from flask import Flask, render_template_string, request, jsonify
import random

app = Flask(__name__)

# Pre-defined continuation templates organized by context
TEMPLATES = {
    'technology': [
        "continues to revolutionize the way we live, work, and interact with the world around us.",
        "opens up unprecedented opportunities for innovation and human progress.",
        "transforms traditional boundaries and creates new possibilities for the future.",
        "empowers individuals and organizations to achieve what was once considered impossible.",
        "bridges gaps between people and cultures, fostering global collaboration and understanding."
    ],
    'future': [
        "holds immense possibilities that we are only beginning to comprehend.",
        "promises to be shaped by the choices and actions we take today.",
        "will be defined by our ability to adapt, innovate, and collaborate.",
        "beckons with opportunities that challenge us to think beyond current limitations.",
        "depends on our collective wisdom and commitment to sustainable progress."
    ],
    'innovation': [
        "requires courage to challenge conventional wisdom and explore uncharted territories.",
        "thrives in environments where creativity meets strategic thinking.",
        "emerges from the intersection of diverse perspectives and bold experimentation.",
        "demands both vision and persistence to transform ideas into reality.",
        "flourishes when supported by resources, talent, and a culture of continuous learning."
    ],
    'leadership': [
        "encompasses the ability to inspire others while staying true to core values.",
        "involves making difficult decisions with clarity, compassion, and conviction.",
        "requires balancing confidence with humility and determination with empathy.",
        "manifests through actions that align words with deeds and vision with execution.",
        "emerges when individuals channel their strengths toward meaningful collective goals."
    ],
    'general': [
        "presents unique challenges and opportunities that require thoughtful consideration.",
        "invites us to explore new perspectives and expand our understanding.",
        "challenges us to think critically and act decisively in pursuit of our goals.",
        "reminds us of the importance of perseverance and adaptability in achieving success.",
        "encourages us to embrace change while staying grounded in our fundamental principles."
    ]
}

# Keywords to identify context
CONTEXT_KEYWORDS = {
    'technology': ['technology', 'digital', 'computer', 'artificial intelligence', 'AI', 'software', 'innovation', 'internet'],
    'future': ['future', 'tomorrow', 'ahead', 'coming', 'next', 'forthcoming', 'prospective'],
    'innovation': ['innovation', 'create', 'invent', 'pioneer', 'breakthrough', 'revolutionary', 'transform'],
    'leadership': ['leadership', 'leader', 'guide', 'inspire', 'manage', 'direct', 'influence', 'govern']
}

def detect_context(text):
    """Detect the context of the text based on keywords"""
    text_lower = text.lower()
    
    for context, keywords in CONTEXT_KEYWORDS.items():
        if any(keyword in text_lower for keyword in keywords):
            return context
    
    return 'general'

def generate_suggestions(text, num_suggestions=3):
    """Generate contextual suggestions based on the input text"""
    context = detect_context(text)
    templates = TEMPLATES.get(context, TEMPLATES['general'])
    
    # Get random unique templates
    selected = random.sample(templates, min(num_suggestions, len(templates)))
    
    # Add some variety to the completions
    suggestions = []
    for template in selected:
        # Sometimes add connecting words
        connectors = ['', 'Indeed, it ', 'Moreover, it ', 'Undoubtedly, it ', 'Furthermore, it ']
        connector = random.choice(connectors)
        
        if connector and template.startswith(('continues', 'opens', 'transforms', 'empowers', 'bridges',
                                              'holds', 'promises', 'will be', 'beckons', 'depends',
                                              'requires', 'thrives', 'emerges', 'demands', 'flourishes',
                                              'encompasses', 'involves', 'manifests', 'presents', 'invites',
                                              'challenges', 'reminds', 'encourages')):
            suggestions.append(connector + template)
        else:
            suggestions.append(template)
    
    return suggestions

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Writing Assistant</title>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Montserrat:wght@300;400;600&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Montserrat', sans-serif;
            background: linear-gradient(135deg, #e0f2fe 0%, #bfdbfe 50%, #dbeafe 100%);
            min-height: 100vh;
            color: #1f2937;
            padding: 20px;
            animation: gradientBG 15s ease infinite;
            background-size: 400% 400%;
        }
        
        @keyframes gradientBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        .container { 
            max-width: 1200px; 
            margin: 0 auto;
            backdrop-filter: blur(10px);
            background: rgba(255, 255, 255, 0.6);
            border-radius: 24px;
            padding: 32px;
            box-shadow: 0 8px 32px rgba(148, 163, 184, 0.15);
        }
        
        .header { 
            text-align: center; 
            margin-bottom: 32px;
            position: relative;
        }
        
        .header::after {
            content: '';
            position: absolute;
            bottom: -16px;
            left: 50%;
            transform: translateX(-50%);
            width: 100px;
            height: 3px;
            background: linear-gradient(90deg, #60a5fa, #3b82f6, #60a5fa);
            border-radius: 999px;
        }
        
        .app-title {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1e40af 0%, #3b82f6 50%, #60a5fa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 1px;
            margin-bottom: 12px;
            text-shadow: 2px 2px 4px rgba(148, 163, 184, 0.1);
        }
        
        .subtitle { font-size: 1.05rem; color: #4b5563; font-weight: 400; letter-spacing: 0.3px; }
        .divider { height: 1px; background: #e5e7eb; width: 80%; margin: 18px auto; border-radius: 999px; }
        .main-grid { display: grid; grid-template-columns: 2fr 1fr; gap: 24px; margin-bottom: 24px; }
        
        .panel {
            background: rgba(255, 255, 255, 0.8);
            border: 1px solid rgba(147, 197, 253, 0.3);
            border-radius: 16px;
            padding: 28px;
            box-shadow: 0 8px 32px rgba(148, 163, 184, 0.15);
            backdrop-filter: blur(8px);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .panel:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 40px rgba(148, 163, 184, 0.2);
        }
        
        .panel-title {
            font-family: 'Playfair Display', serif;
            font-size: 1.6rem;
            background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 12px;
            text-shadow: 2px 2px 4px rgba(148, 163, 184, 0.1);
        }
        
        textarea {
            width: 100%;
            height: 300px;
            background: rgba(255, 255, 255, 0.9);
            color: #1e40af;
            border: 1px solid rgba(147, 197, 253, 0.5);
            border-radius: 12px;
            padding: 20px;
            font-size: 1.05rem;
            font-family: 'Montserrat', sans-serif;
            resize: vertical;
            transition: all 0.3s ease;
            box-shadow: inset 0 2px 4px rgba(148, 163, 184, 0.1);
        }
        
        textarea:focus {
            outline: none;
            border-color: #3b82f6;
            background: rgba(255, 255, 255, 0.95);
            box-shadow: inset 0 2px 4px rgba(148, 163, 184, 0.1),
                       0 0 0 3px rgba(59, 130, 246, 0.15);
        }
        
        button {
            background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
            color: #ffffff;
            border: none;
            border-radius: 12px;
            padding: 14px 28px;
            font-size: 1rem;
            font-weight: 600;
            font-family: 'Montserrat', sans-serif;
            letter-spacing: 0.5px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 6px 18px rgba(37, 99, 235, 0.25);
            position: relative;
            overflow: hidden;
        }
        
        button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(
                90deg,
                transparent 0%,
                rgba(255, 255, 255, 0.2) 50%,
                transparent 100%
            );
            transition: left 0.5s ease;
        }
        
        button:hover {
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(29, 78, 216, 0.35);
        }
        
        button:hover::before {
            left: 100%;
        }
        button:disabled { opacity: 0.5; cursor: not-allowed; transform: none; }
        .button-group { display: flex; gap: 12px; margin-top: 16px; }
        .stats-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-bottom: 16px; }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.8);
            padding: 20px;
            border-radius: 14px;
            border: 1px solid rgba(147, 197, 253, 0.3);
            text-align: center;
            transition: all 0.3s ease;
            backdrop-filter: blur(8px);
        }
        
        .stat-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(148, 163, 184, 0.15);
            background: rgba(255, 255, 255, 0.9);
        }
        
        .stat-value {
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-family: 'Playfair Display', serif;
            text-shadow: 2px 2px 4px rgba(148, 163, 184, 0.1);
        }
        
        .stat-label { 
            font-size: 0.9rem; 
            color: #1e40af; 
            margin-top: 6px;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .suggestions-container { margin-top: 32px; }
        
        .suggestion-box {
            background: rgba(255, 255, 255, 0.8);
            padding: 24px;
            border-radius: 14px;
            border: 1px solid rgba(147, 197, 253, 0.3);
            margin-bottom: 16px;
            transition: all 0.3s ease;
            cursor: pointer;
            backdrop-filter: blur(8px);
            position: relative;
            overflow: hidden;
        }
        
        .suggestion-box::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #60a5fa, #3b82f6, #60a5fa);
            transform: scaleX(0);
            transition: transform 0.3s ease;
        }
        
        .suggestion-box:hover { 
            border-color: rgba(59, 130, 246, 0.5);
            transform: translateX(8px);
            box-shadow: 0 12px 30px rgba(37, 99, 235, 0.12);
            background: rgba(255, 255, 255, 0.9);
        }
        
        .suggestion-box:hover::before {
            transform: scaleX(1);
        }
        
        .suggestion-label { 
            color: #1e40af;
            font-weight: 700;
            font-size: 1.1rem;
            margin-bottom: 12px;
            font-family: 'Playfair Display', serif;
            letter-spacing: 0.5px;
        }
        
        .suggestion-text { 
            color: #1f2937;
            font-size: 1.05rem;
            line-height: 1.8;
            text-shadow: 0 1px 2px rgba(148, 163, 184, 0.05);
        }
        
        .loader {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(37, 99, 235, 0.25);
            border-radius: 50%;
            border-top-color: #2563eb;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin { to { transform: rotate(360deg); } }
        
        .info-box {
            background: #f8fafc;
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 16px;
            margin-top: 16px;
        }
        
        .info-title { color: #111827; font-weight: 700; margin-bottom: 6px; font-family: 'Playfair Display', serif; }
        .info-text { color: #374151; font-size: 0.95rem; line-height: 1.6; }
        .examples { margin-top: 24px; }
        
        .example-btn {
            background: rgba(219, 234, 254, 0.6);
            border: 1px solid rgba(147, 197, 253, 0.3);
            padding: 12px 20px;
            margin: 6px;
            border-radius: 10px;
            color: #1e40af;
            cursor: pointer;
            display: inline-block;
            transition: all 0.3s ease;
            font-size: 0.95rem;
            font-weight: 500;
            backdrop-filter: blur(4px);
        }
        
        .example-btn:hover { 
            background: rgba(191, 219, 254, 0.8);
            border-color: rgba(59, 130, 246, 0.5);
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(37, 99, 235, 0.1);
        }
        
        .alert { padding: 12px 16px; border-radius: 10px; margin: 12px 0; font-weight: 500; }
        .alert-success { background: rgba(34, 197, 94, 0.12); border: 1px solid #22C55E; color: #166534; }
        .alert-warning { background: rgba(251, 146, 60, 0.12); border: 1px solid #FB923C; color: #7c2d12; }
        .alert-error { background: rgba(239, 68, 68, 0.12); border: 1px solid #EF4444; color: #7f1d1d; }
        
        @media (max-width: 968px) {
            .main-grid { grid-template-columns: 1fr; }
            .app-title { font-size: 2rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1 class="app-title">Writing Assistant</h1>
            <p class="subtitle">Compose better with clear, contextual suggestions.</p>
            <div class="divider"></div>
        </div>
        
        <div class="main-grid">
            <div class="panel">
                <h2 class="panel-title">📝 Your Document</h2>
                <textarea id="userText" placeholder="Start writing here... 'In the world of artificial intelligence, a new era begins when...'"></textarea>
                
                <div class="button-group">
                    <button id="generateBtn" onclick="generateSuggestions()">✨ Generate Suggestions</button>
                    <button onclick="clearText()" style="background: #ef4444;">🗑️ Clear All</button>
                </div>
                
                <div id="alertBox"></div>
            </div>
            
            <div class="panel">
                <h2 class="panel-title">⚙️ Settings</h2>
                
                <div class="controls">
                    <div class="control-group">
                        <label for="numSuggestions">📚 Number of Suggestions: <span id="numSuggestionsValue">3</span></label>
                        <input type="range" id="numSuggestions" min="1" max="5" value="3" oninput="updateSlider('numSuggestions')" style="width: 100%; height: 6px; border-radius: 5px; background: #e5e7eb; outline: none; -webkit-appearance: none;">
                    </div>
                </div>
                
                <div class="stats-grid" style="margin-top: 30px;">
                    <div class="stat-card">
                        <div class="stat-value" id="wordCount">0</div>
                        <div class="stat-label">Words</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value" id="charCount">0</div>
                        <div class="stat-label">Characters</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value" id="sentenceCount">0</div>
                        <div class="stat-label">Sentences</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value" id="suggestionCount">0</div>
                        <div class="stat-label">Suggestions</div>
                    </div>
                </div>
                
                <div class="info-box">
                    <div class="info-title">⚙️ Assistant Engine</div>
                    <div class="info-text">
                        <strong>Type:</strong> Contextual Intelligence<br>
                        <strong>Mode:</strong> Instant Response<br>
                        <strong>Status:</strong> Ready
                    </div>
                </div>
            </div>
        </div>
        
        <div id="suggestionsContainer"></div>
        
        <div class="panel examples">
            <h2 class="panel-title">📚 Writing Prompts</h2>
            <p style="color: #4b5563; margin-bottom: 20px;">Choose a prompt to get started</p>
            <div>
                <span class="example-btn" onclick="useExample('In the realm of artificial intelligence, a new era dawns where')">✨ AI Revolution</span>
                <span class="example-btn" onclick="useExample('The future of technology holds magnificent possibilities, as')">🔮 Future Tech</span>
                <span class="example-btn" onclick="useExample('Within the grand halls of innovation, brilliant minds gather to')">💡 Innovation</span>
                <span class="example-btn" onclick="useExample('As the digital revolution transforms our world, we discover that')">🌐 Digital Age</span>
                <span class="example-btn" onclick="useExample('The art of leadership requires wisdom, courage, and the ability to')">🧭 Leadership</span>
            </div>
        </div>
        
        <div class="divider" style="margin-top: 32px;"></div>
        <div style="text-align: center; padding: 20px;">
            <p style="font-size: 1.05rem; margin-bottom: 8px; color: #1f2937;">Powered by Contextual Intelligence</p>
            <p style="font-size: 0.9rem; color: #6b7280;">Crafted with care • Built with Flask</p>
        </div>
    </div>
    
    <script>
        const userTextArea = document.getElementById('userText');
        userTextArea.addEventListener('input', updateStats);
        
        function updateStats() {
            const text = userTextArea.value;
            document.getElementById('wordCount').textContent = text.trim() ? text.trim().split(/\\s+/).length : 0;
            document.getElementById('charCount').textContent = text.length;
            document.getElementById('sentenceCount').textContent = (text.match(/[.!?]+/g) || []).length;
        }
        
        function updateSlider(id) {
            document.getElementById(id + 'Value').textContent = document.getElementById(id).value;
        }
        
        function showAlert(message, type = 'success') {
            const alertBox = document.getElementById('alertBox');
            alertBox.innerHTML = `<div class="alert alert-${type}">${message}</div>`;
            setTimeout(() => { alertBox.innerHTML = ''; }, 5000);
        }
        
        async function generateSuggestions() {
            const text = userTextArea.value.trim();
            if (!text || text.length < 5) {
                showAlert('⚠️ Please write at least a few words to begin!', 'warning');
                return;
            }
            
            const btn = document.getElementById('generateBtn');
            btn.disabled = true;
            btn.innerHTML = '<span class="loader"></span> Generating suggestions...';
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        text: text,
                        num_suggestions: parseInt(document.getElementById('numSuggestions').value)
                    })
                });
                
                const data = await response.json();
                if (data.success) {
                    displaySuggestions(data.suggestions);
                    document.getElementById('suggestionCount').textContent = data.suggestions.length;
                    showAlert('Suggestions generated successfully.', 'success');
                } else {
                    showAlert('❌ Error: ' + data.error, 'error');
                }
            } catch (error) {
                showAlert('❌ Network error: ' + error.message, 'error');
            } finally {
                btn.disabled = false;
                btn.innerHTML = '✨ Generate Suggestions';
            }
        }
        
        function displaySuggestions(suggestions) {
            const container = document.getElementById('suggestionsContainer');
            if (suggestions.length === 0) {
                container.innerHTML = '';
                return;
            }
            
            let html = '<div class="divider"></div>';
            html += '<div class="panel"><h2 class="panel-title">� Suggestions</h2>';
            html += '<p style="color: #4b5563; margin-bottom: 16px;">Click any suggestion to append it to your document</p>';
            
            suggestions.forEach((suggestion, index) => {
                html += `
                    <div class="suggestion-box" onclick="useSuggestion(${index})">
                        <div class="suggestion-label">Suggestion ${index + 1}</div>
                        <div class="suggestion-text">${escapeHtml(suggestion)}</div>
                    </div>
                `;
            });
            
            html += '</div>';
            container.innerHTML = html;
            container.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        
        function useSuggestion(index) {
            const suggestionText = document.querySelectorAll('.suggestion-text')[index].textContent;
            userTextArea.value += ' ' + suggestionText;
            updateStats();
            document.getElementById('suggestionsContainer').innerHTML = '';
            document.getElementById('suggestionCount').textContent = '0';
            showAlert('✅ Suggestion added to your manuscript!', 'success');
            userTextArea.scrollIntoView({ behavior: 'smooth' });
        }
        
        function clearText() {
            userTextArea.value = '';
            document.getElementById('suggestionsContainer').innerHTML = '';
            document.getElementById('suggestionCount').textContent = '0';
            updateStats();
            showAlert('🗑️ All content cleared!', 'warning');
        }
        
        function useExample(text) {
            userTextArea.value = text;
            updateStats();
            userTextArea.focus();
            userTextArea.scrollIntoView({ behavior: 'smooth' });
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        updateStats();
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        text = data.get('text', '')
        num_suggestions = data.get('num_suggestions', 3)
        
        if not text:
            return jsonify({'success': False, 'error': 'No text provided'})
        
        suggestions = generate_suggestions(text, num_suggestions)
        return jsonify({'success': True, 'suggestions': suggestions})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("Writing Assistant")
    print("="*60)
    print("\nServer is ready.")
    print("Open your browser and go to: http://localhost:8080")
    print("Press CTRL+C to stop the server\n")

    app.run(host='0.0.0.0', port=8080, debug=False)
