# MovieMinder: Modular Backend Architecture

A console-based movie ticketing backend designed using modular programming principles in Python and integrated with a MySQL relational database.

 Project Architecture
The codebase is refactored into distinct functional modules to ensure a clean separation of concerns:
- `database.py`: Manages server connectivity, initialization sequences, and foundational structural schema creations for relational tables (`Movies`, `Buyers`, `Tickets`).
- `operations.py`: Contains operational core drivers including seat selection validation, ticket booking logs, runtime data filters, and inventory state rollbacks.
- `main.py`: The main entry point driving the user loop interface, input handling, and cross-module tracking.

## 🛠️ Tech Stack
- Language: Python 3.x
- Database: MySQL
- Connector: `mysql-connector-python`
