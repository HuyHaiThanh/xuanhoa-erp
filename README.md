### Xuân Hòa ERP

Customizations for Xuân Hòa company

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app xuanhoa
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/xuanhoa
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

# Xuân Hòa ERP - Customizations

Custom app for Công ty TNHH Thương mại và Dịch vụ Xuân Hòa Thái Bình

## Features

- Simplified DocTypes for small manufacturing company (15 employees)
- Focus on 9 essential DocTypes only
- Vietnamese UI and workflows
- Update Stock feature enabled by default

## Installation

```bash
# Install app
bench --site [site-name] install-app xuanhoa

# Migrate
bench --site [site-name] migrate
```

## Customizations

### Master Data (3 DocTypes)
1. Customer - Simplified to 6 fields
2. Supplier - Simplified to 4 fields  
3. Item - Simplified to 9 fields

### Transactions (6 DocTypes)
4. Sales Order - Optional, 6 fields
5. Purchase Order - Optional, 6 fields
6. Sales Invoice - **Update Stock enabled**, 6 fields
7. Purchase Invoice - **Update Stock enabled**, 6 fields
8. Stock Entry - Rarely used, 9 fields
9. Payment Entry - 6 fields

## Usage

See documentation at `/home/huyb/erpnext/frappe-bench/docs/`

## License

MIT
