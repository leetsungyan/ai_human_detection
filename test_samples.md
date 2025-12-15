# Test Samples for AI vs Human Text Classification

## AI-Generated Samples

### Sample 1: Technical Description
```
Artificial intelligence has revolutionized numerous industries by providing innovative solutions to complex problems. Machine learning algorithms enable systems to learn from data and make intelligent decisions without explicit programming. This technological advancement continues to shape the future of automation and data analysis.
```

### Sample 2: Academic Style
```
The implementation of neural networks in natural language processing has led to significant improvements in text generation capabilities. Modern language models can produce coherent, contextually relevant content that closely mimics human writing patterns. This progress represents a major milestone in the field of computational linguistics.
```

### Sample 3: Formal Business
```
We are pleased to announce that our organization has successfully completed the integration of advanced analytics tools into our existing infrastructure. This implementation will enhance operational efficiency and provide valuable insights for strategic decision-making processes. We remain committed to delivering exceptional value to our stakeholders.
```

## Human-Written Samples

### Sample 1: Casual Conversation
```
hey so I went to the store today and it was kinda crazy lol. they were out of milk AGAIN. like seriously? anyway grabbed some other stuff and headed home. weather's been pretty nice lately btw
```

### Sample 2: Personal Blog
```
You know what really bugs me? When people don't signal before changing lanes. Like, it's literally one small movement of your finger! Happened to me THREE times today on my way to work. I swear, some days I wonder if anyone even remembers their driving test...
```

### Sample 3: Social Media Post
```
omg just tried that new bubble tea place downtown!! 🧋✨ the taro flavor is AMAZING but maybe a bit too sweet for me?? still gonna go back tho haha. anyone wanna come with next time? 
also they have the cutest cups ever, totally instagram worthy 📸
```

## Mixed/Ambiguous Samples

### Sample 1: Edited AI Content
```
I've been thinking about how AI is changing our daily lives. It's pretty wild when you stop and think about it - from smart home devices to recommendation algorithms, we're surrounded by this technology. Makes me wonder where we'll be in 5 years, you know?
```

### Sample 2: Professional Email
```
Dear Team,

Thank you for your continued efforts on the project. I wanted to take a moment to address the feedback from our recent meeting. Moving forward, please ensure that all documentation is submitted by the end of the week.

Best regards
```

## Testing Instructions

1. Run the program: `python main.py`
2. Copy one of the samples above
3. Paste into the program
4. Type `END` and press Enter
5. Compare the results with expected classification

## Expected Results Guide

- **AI Samples**: Should show AI% > 70%
- **Human Samples**: Should show Human% > 60%
- **Mixed Samples**: May vary, typically 40-60% either way
