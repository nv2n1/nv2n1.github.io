---
title: "rexplorer(1)"
name: "rexplorer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rexplorer/"
description: "rexplorer – rexplorer"
---

<p>rexplorer – rexplorer</p> <h2>SYNOPSIS</h2>
<pre><code>rexplorer</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--action</b></dt> 
<dd>Action digest to view. Must be of the form &lt;hash&gt;/&lt;size&gt; [optional]</dd> 
<dt><b>--root-digest</b></dt> 
<dd>Root directory digest. Must be of the form &lt;hash&gt;/&lt;size&gt; [optional]</dd> 
<dt><b>--depth</b></dt> 
<dd>How many levels of the input root to fetch, a negative value means print the entire root [optional, default = 1]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional, default = &quot;SHA256&quot;]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd> 
<dt><b>--pretty</b></dt> 
<dd>Print human readable JSON [optional]</dd> 
<dt><b>--remote</b></dt> 
<dd>URL for all services [optional]</dd> 
<dt><b>--instance</b></dt> 
<dd>Instance for all services [optional]</dd> 
<dt><b>--server-cert</b></dt> 
<dd>Server TLS certificate for all services (PEM-encoded) [optional]</dd> 
<dt><b>--client-key</b></dt> 
<dd>Client private TLS key far all services (PEM-encoded) [optional]</dd> 
<dt><b>--client-cert</b></dt> 
<dd>Client TLS certificate for all services (PEM-encoded) [optional]</dd> 
<dt><b>--access-token</b></dt> 
<dd>Authentication token for all services (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--token-reload-interval</b></dt> 
<dd>Default access token refresh timeout [optional]</dd> 
<dt><b>--googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for all services [optional]</dd> 
<dt><b>--credential-helper</b></dt> 
<dd>Credential helper executable for all services [optional]</dd> 
<dt><b>--retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for all services [optional]</dd> 
<dt><b>--retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for all services [optional]</dd> 
<dt><b>--retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for all services, e.g. 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--request-timeout</b></dt> 
<dd>Timeout for gRPC requests for all services (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for all services, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for all services (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for all services (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--cas-remote</b></dt> 
<dd>URL for the CAS service [optional]</dd> 
<dt><b>--cas-instance</b></dt> 
<dd>Name of the CAS instance [optional]</dd> 
<dt><b>--cas-server-cert</b></dt> 
<dd>Server TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--cas-client-key</b></dt> 
<dd>Client private TLS key for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--cas-client-cert</b></dt> 
<dd>Client TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--cas-access-token</b></dt> 
<dd>Authentication token for CAS (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--cas-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for CAS service [optional]</dd> 
<dt><b>--cas-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for CAS service [optional]</dd> 
<dt><b>--cas-credential-helper</b></dt> 
<dd>Credential helper executable for CAS service [optional]</dd> 
<dt><b>--cas-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for CAS service [optional]</dd> 
<dt><b>--cas-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for CAS service [optional]</dd> 
<dt><b>--cas-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for CAS service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--cas-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for CAS service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--cas-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for CAS service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--cas-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for CAS service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--cas-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for CAS service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--ac-remote</b></dt> 
<dd>URL for the Action Cache service [optional]</dd> 
<dt><b>--ac-instance</b></dt> 
<dd>Name of the Action Cache instance [optional]</dd> 
<dt><b>--ac-server-cert</b></dt> 
<dd>Server TLS certificate for Action Cache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-client-key</b></dt> 
<dd>Client private TLS key for Action Cache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-client-cert</b></dt> 
<dd>Client TLS certificate for Action Cache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-access-token</b></dt> 
<dd>Authentication token for Action Cache (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--ac-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for Action Cache service [optional]</dd> 
<dt><b>--ac-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for Action Cache service [optional]</dd> 
<dt><b>--ac-credential-helper</b></dt> 
<dd>Credential helper executable for Action Cache service [optional]</dd> 
<dt><b>--ac-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for Action Cache service [optional]</dd> 
<dt><b>--ac-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for Action Cache service [optional]</dd> 
<dt><b>--ac-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for Action Cache service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--ac-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for Action Cache service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--ac-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for Action Cache service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--ac-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for Action Cache service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--ac-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for Action Cache service (valid options are 'round_robin' and 'grpclb') [optional]</dd>
</dl>
