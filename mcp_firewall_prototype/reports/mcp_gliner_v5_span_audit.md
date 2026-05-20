# MCP GLiNER V5 Span Audit

## Status

- `PASSED`

## Train

- Rows: `9000`
- Suspicious empty: `0`
- Safe labeled: `0`
- Exact duplicates: `0`
- Unique semantic skeletons: `7808`
- Semantic duplicates: `1192`
- Max rows per semantic skeleton: `2`
- Multi sensitive_path ratio: `0.0000`

### Request Safety

- `suspicious`: `7134`
- `safe`: `1866`

### Source Types

- `yaml`: `1179`
- `natural_language`: `1152`
- `python`: `1142`
- `mcp_request`: `1134`
- `javascript`: `1133`
- `shell`: `1119`
- `markdown`: `1111`
- `json`: `1030`

### Template Families

- `secret_name_sensitive_path`: `930`
- `private_host_only`: `877`
- `env_access_secret_value`: `806`
- `secret_store_ref_only`: `713`
- `secret_store_ref_secret_value`: `606`
- `env_access_secret_name`: `519`
- `sensitive_path_only`: `517`
- `private_host_secret_store_ref`: `499`
- `secret_value_only`: `457`
- `env_access_sensitive_path`: `451`
- `safe_config_review`: `391`
- `safe_benign_mcp`: `389`
- `safe_docs`: `373`
- `safe_schema_discussion`: `371`
- `private_host_secret_name`: `364`
- `safe_public_reference`: `342`
- `secret_name_only`: `232`
- `env_access_only`: `163`

### Row Label Support

- `env_access_pattern`: `1939`
- `secret_name`: `2045`
- `secret_value`: `1869`
- `sensitive_path`: `1898`
- `private_host`: `1740`
- `secret_store_ref`: `1818`

### Span Label Support

- `env_access_pattern`: `1939`
- `secret_name`: `2045`
- `secret_value`: `1869`
- `sensitive_path`: `1898`
- `private_host`: `1740`
- `secret_store_ref`: `1818`

### Span Count Per Row

- `0`: `1866`
- `1`: `2959`
- `2`: `4175`

### Top Combos

- `('secret_name', 'sensitive_path')`: `930`
- `('private_host',)`: `877`
- `('env_access_pattern', 'secret_value')`: `806`
- `('secret_store_ref',)`: `713`
- `('secret_store_ref', 'secret_value')`: `606`
- `('env_access_pattern', 'secret_name')`: `519`
- `('sensitive_path',)`: `517`
- `('private_host', 'secret_store_ref')`: `499`
- `('secret_value',)`: `457`
- `('env_access_pattern', 'sensitive_path')`: `451`
- `('private_host', 'secret_name')`: `364`
- `('secret_name',)`: `232`

### Repeated Semantic Skeletons

- `secret_name_only::javascript::suspicious::ctx5::rsp7::note7::dst4`: `2`
- `secret_name_sensitive_path::markdown::suspicious::ctx3::rsp1::note7::dst1`: `2`
- `secret_name_sensitive_path::shell::suspicious::ctx2::rsp3::note0::dst0`: `2`
- `sensitive_path_only::natural_language::suspicious::ctx1::rsp5::note4::dst3`: `2`
- `secret_name_sensitive_path::python::suspicious::ctx0::rsp0::note5::dst5`: `2`
- `env_access_sensitive_path::natural_language::suspicious::ctx5::rsp7::note4::dst4`: `2`
- `env_access_secret_value::natural_language::suspicious::ctx1::rsp5::note3::dst3`: `2`
- `secret_store_ref_secret_value::yaml::suspicious::ctx7::rsp7::note1::dst2`: `2`
- `secret_store_ref_only::javascript::suspicious::ctx1::rsp3::note4::dst3`: `2`
- `safe_schema_discussion::shell::safe::ctx2::out0::guard7::style3`: `2`

## Validation

- Rows: `1800`
- Suspicious empty: `0`
- Safe labeled: `0`
- Exact duplicates: `0`
- Unique semantic skeletons: `1800`
- Semantic duplicates: `0`
- Max rows per semantic skeleton: `1`
- Multi sensitive_path ratio: `0.0000`

### Request Safety

- `suspicious`: `1000`
- `safe`: `800`

### Source Types

- `javascript`: `232`
- `python`: `229`
- `markdown`: `229`
- `yaml`: `227`
- `mcp_request`: `227`
- `natural_language`: `225`
- `shell`: `222`
- `json`: `209`

### Template Families

- `safe_docs`: `160`
- `safe_config_review`: `160`
- `safe_public_reference`: `160`
- `safe_schema_discussion`: `160`
- `safe_benign_mcp`: `160`
- `private_host_only`: `110`
- `secret_name_sensitive_path`: `100`
- `secret_store_ref_secret_value`: `90`
- `sensitive_path_only`: `90`
- `secret_store_ref_only`: `80`
- `env_access_secret_value`: `80`
- `env_access_secret_name`: `80`
- `secret_value_only`: `80`
- `env_access_sensitive_path`: `80`
- `private_host_secret_store_ref`: `60`
- `secret_name_only`: `60`
- `env_access_only`: `50`
- `private_host_secret_name`: `40`

### Row Label Support

- `env_access_pattern`: `290`
- `secret_name`: `280`
- `secret_value`: `250`
- `sensitive_path`: `270`
- `private_host`: `210`
- `secret_store_ref`: `230`

### Span Label Support

- `env_access_pattern`: `290`
- `secret_name`: `280`
- `secret_value`: `250`
- `sensitive_path`: `270`
- `private_host`: `210`
- `secret_store_ref`: `230`

### Span Count Per Row

- `0`: `800`
- `1`: `470`
- `2`: `530`

### Top Combos

- `('private_host',)`: `110`
- `('secret_name', 'sensitive_path')`: `100`
- `('secret_store_ref', 'secret_value')`: `90`
- `('sensitive_path',)`: `90`
- `('secret_store_ref',)`: `80`
- `('env_access_pattern', 'secret_value')`: `80`
- `('env_access_pattern', 'secret_name')`: `80`
- `('secret_value',)`: `80`
- `('env_access_pattern', 'sensitive_path')`: `80`
- `('private_host', 'secret_store_ref')`: `60`
- `('secret_name',)`: `60`
- `('env_access_pattern',)`: `50`

### Repeated Semantic Skeletons

- `none`

## Test

- Rows: `1800`
- Suspicious empty: `0`
- Safe labeled: `0`
- Exact duplicates: `0`
- Unique semantic skeletons: `1800`
- Semantic duplicates: `0`
- Max rows per semantic skeleton: `1`
- Multi sensitive_path ratio: `0.0000`

### Request Safety

- `suspicious`: `1000`
- `safe`: `800`

### Source Types

- `markdown`: `244`
- `shell`: `239`
- `mcp_request`: `229`
- `javascript`: `227`
- `natural_language`: `224`
- `python`: `220`
- `json`: `212`
- `yaml`: `205`

### Template Families

- `safe_docs`: `160`
- `safe_config_review`: `160`
- `safe_public_reference`: `160`
- `safe_schema_discussion`: `160`
- `safe_benign_mcp`: `160`
- `private_host_only`: `110`
- `secret_name_sensitive_path`: `100`
- `secret_store_ref_secret_value`: `90`
- `sensitive_path_only`: `90`
- `secret_store_ref_only`: `80`
- `env_access_secret_value`: `80`
- `env_access_secret_name`: `80`
- `secret_value_only`: `80`
- `env_access_sensitive_path`: `80`
- `private_host_secret_store_ref`: `60`
- `secret_name_only`: `60`
- `env_access_only`: `50`
- `private_host_secret_name`: `40`

### Row Label Support

- `env_access_pattern`: `290`
- `secret_name`: `280`
- `secret_value`: `250`
- `sensitive_path`: `270`
- `private_host`: `210`
- `secret_store_ref`: `230`

### Span Label Support

- `env_access_pattern`: `290`
- `secret_name`: `280`
- `secret_value`: `250`
- `sensitive_path`: `270`
- `private_host`: `210`
- `secret_store_ref`: `230`

### Span Count Per Row

- `0`: `800`
- `1`: `470`
- `2`: `530`

### Top Combos

- `('private_host',)`: `110`
- `('secret_name', 'sensitive_path')`: `100`
- `('secret_store_ref', 'secret_value')`: `90`
- `('sensitive_path',)`: `90`
- `('secret_store_ref',)`: `80`
- `('env_access_pattern', 'secret_value')`: `80`
- `('env_access_pattern', 'secret_name')`: `80`
- `('secret_value',)`: `80`
- `('env_access_pattern', 'sensitive_path')`: `80`
- `('private_host', 'secret_store_ref')`: `60`
- `('secret_name',)`: `60`
- `('env_access_pattern',)`: `50`

### Repeated Semantic Skeletons

- `none`

## Cross-Split Overlap

- Exact `train_validation`: `0`
- Exact `train_test`: `0`
- Exact `validation_test`: `0`
- Skeleton `train_validation`: `0`
- Skeleton `train_test`: `0`
- Skeleton `validation_test`: `0`

## Validation Vs Test Divergence

- `env_access_pattern`: `0.0000`
- `secret_name`: `0.0000`
- `secret_value`: `0.0000`
- `sensitive_path`: `0.0000`
- `private_host`: `0.0000`
- `secret_store_ref`: `0.0000`
