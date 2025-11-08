# contract-invoice-extractor

project about one thing

pulling clean fields out of ugly scanned contracts / invoices

what it is

- wraps vision-language models (donut / layoutlmv3 or your own fine-tuned ckpts)
- runs them on pdf / image inputs to get raw predictions
- post-process with regex + pydantic validators so values are actually usable
- optional llm repair step for weird edge cases
- outputs neat json / csv for downstream systems or review

stack

- python
- fastapi api for `POST /extract`
- transformers (donut, layoutlmv3)
- opencv + pillow for basic image prep
- pydantic for schema + validation
- regex based cleanups
- optional llm client (openai style) to repair broken fields

single folder  
minimal glue but shows you understand doc ai + validation pipeline
