# Decision Log

## Assumptions

- Monday.com contains all required business data.
- Boards are read-only.
- Missing values are treated as Unknown.
- AI answers are generated using live Monday.com data.

## Technology Choices

Python

Chosen because of its rich ecosystem for AI and data analytics.

Streamlit

Chosen for rapid deployment of a conversational web application.

Gemini

Chosen due to free API access and strong reasoning capabilities.

Monday.com GraphQL API

Used to dynamically retrieve board data instead of hardcoding CSV files.

## Trade-offs

Instead of creating custom analytics pipelines, AI generates business insights directly from the board data.

This improves development speed within the 6-hour assignment timeline.

## Leadership Update Interpretation

Leadership Update was interpreted as an executive dashboard summarizing:

- Sales pipeline
- Operational status
- Data quality
- Business risks
- Recommendations

## Future Improvements

- Role-based authentication
- Scheduled reports
- Email integration
- Advanced analytics
- Predictive forecasting