## ADDED Requirements

### Requirement: Text Input
The system SHALL accept text input from users via a command-line interface.

#### Scenario: User provides text input
- **WHEN** the program starts
- **THEN** it prompts the user to enter or paste text
- **AND** accepts multi-line text input

#### Scenario: Empty input handling
- **WHEN** the user provides empty or whitespace-only input
- **THEN** the system SHALL display an error message
- **AND** prompt for valid input again

### Requirement: AI vs Human Classification
The system SHALL classify the input text as either AI-generated or human-written using a pre-trained model.

#### Scenario: Classification with valid text
- **WHEN** user submits valid text input
- **THEN** the system SHALL process the text through the classification model
- **AND** return probability scores for AI and Human categories

#### Scenario: Model loading
- **WHEN** the program starts for the first time
- **THEN** the system SHALL download and cache the pre-trained model from Hugging Face
- **AND** load the model into memory for inference

### Requirement: Result Display
The system SHALL display classification results as clear percentage values for both AI and Human probabilities.

#### Scenario: Display results immediately
- **WHEN** classification is complete
- **THEN** the system SHALL display results in the format:
  - "AI: X.XX%"
  - "Human: Y.YY%"
- **AND** the percentages SHALL sum to 100%

#### Scenario: Result interpretation
- **WHEN** displaying results
- **THEN** the system SHALL highlight the higher probability category
- **AND** provide a clear interpretation (e.g., "This text appears to be AI-generated" if AI% > 50%)

### Requirement: Performance and Responsiveness
The system SHALL provide results within a reasonable timeframe for typical text inputs.

#### Scenario: Processing time
- **WHEN** text of up to 1000 words is submitted
- **THEN** the system SHALL return results within 10 seconds on CPU
- **AND** provide a loading indicator during processing

#### Scenario: Model efficiency
- **WHEN** the model is loaded
- **THEN** it SHALL support CPU-based inference
- **AND** require less than 2GB of RAM for typical operation
