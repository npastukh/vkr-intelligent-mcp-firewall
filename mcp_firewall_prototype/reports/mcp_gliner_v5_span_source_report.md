# MCP GLiNER V5 Span Source Report

- Rows: `14471`

## Request Safety

- `suspicious`: `10388`
- `safe`: `4083`

## Source Types

- `natural_language`: `1836`
- `yaml`: `1836`
- `mcp_request`: `1830`
- `javascript`: `1829`
- `markdown`: `1827`
- `python`: `1819`
- `shell`: `1819`
- `json`: `1675`

## Template Families

- `secret_name_sensitive_path`: `1287`
- `private_host_only`: `1247`
- `env_access_secret_value`: `1100`
- `secret_store_ref_only`: `992`
- `secret_store_ref_secret_value`: `900`
- `safe_benign_mcp`: `837`
- `safe_config_review`: `834`
- `safe_docs`: `819`
- `safe_schema_discussion`: `815`
- `sensitive_path_only`: `795`
- `env_access_secret_name`: `780`
- `safe_public_reference`: `778`
- `secret_value_only`: `700`
- `private_host_secret_store_ref`: `700`
- `env_access_sensitive_path`: `697`
- `private_host_secret_name`: `500`
- `secret_name_only`: `394`
- `env_access_only`: `296`

## Row Label Support

- `env_access_pattern`: `2873`
- `secret_name`: `2961`
- `secret_value`: `2700`
- `sensitive_path`: `2779`
- `private_host`: `2447`
- `secret_store_ref`: `2592`

## Top Combos

- `('secret_name', 'sensitive_path')`: `1287`
- `('private_host',)`: `1247`
- `('env_access_pattern', 'secret_value')`: `1100`
- `('secret_store_ref',)`: `992`
- `('secret_store_ref', 'secret_value')`: `900`
- `('sensitive_path',)`: `795`
- `('env_access_pattern', 'secret_name')`: `780`
- `('secret_value',)`: `700`
- `('private_host', 'secret_store_ref')`: `700`
- `('env_access_pattern', 'sensitive_path')`: `697`
- `('private_host', 'secret_name')`: `500`
- `('secret_name',)`: `394`
