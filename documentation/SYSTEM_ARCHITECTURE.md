# System Architecture
- `application/` PySide6 desktop shell (studio, historical_environment, preservation_archive).
- `painting_engine/` future physical painting simulation (C++/Qt later if performance needs it).
- `ai_engine/` PyTorch/OpenCV analysis modules (artwork, colour, texture, stroke).
- `knowledge_base/` JSON records plus the SQLite file `artisan.db`.
- `database/` schema.sql and db.py (the only code that touches SQLite setup).
- `datasets/` originals are kept apart from AI reconstructions and never overwritten.
Why modular: each system can grow or be replaced without breaking the others.
