---
title: "buildbox-worker(1)"
name: "buildbox-worker"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbox-worker/"
description: "buildbox-worker – buildbox-worker"
---

<p>buildbox-worker – buildbox-worker</p> <h2>SYNOPSIS</h2>
<pre><code>buildbox-worker</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--instance</b></dt> 
<dd>Instance name to pass to the Remote Workers API and the CAS servers [optional, default = &quot;&quot;]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional, default = &quot;SHA256&quot;]</dd> 
<dt><b>--concurrent-jobs</b></dt> 
<dd>Number of jobs to run at once, defaults to running one job at a time [optional, default = 1]</dd> 
<dt><b>--stop-after</b></dt> 
<dd>Terminate after running the given number of jobs, defaults to non-terminating [optional, default = <b>-1]</b></dd> 
<dt><b>--consecutive-errors-threshold</b></dt> 
<dd>Mark worker as UNHEALTHY after N consecutive errors, disabled by default (0 = disabled) [optional, default = 0]</dd> 
<dt><b>--priority</b></dt> 
<dd>Worker priority for job scheduling. A lower value means that the worker should be more prioritized than workers having a greater priority value. [optional, default = 0]</dd> 
<dt><b>--disk-usage-health-check</b></dt> 
<dd>Mark worker as UNHEALTHY if disk usage exceeds threshold. Format: <b>--disk-usage-health-check=</b>/path:80% Can be specified multiple times for different paths. [optional]</dd> 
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
<dt><b>--bots-remote</b></dt> 
<dd>URL for the Bots service [optional]</dd> 
<dt><b>--bots-instance</b></dt> 
<dd>Name of the Bots instance [optional]</dd> 
<dt><b>--bots-server-cert</b></dt> 
<dd>Server TLS certificate for Bots (PEM-encoded) [optional]</dd> 
<dt><b>--bots-client-key</b></dt> 
<dd>Client private TLS key for Bots (PEM-encoded) [optional]</dd> 
<dt><b>--bots-client-cert</b></dt> 
<dd>Client TLS certificate for Bots (PEM-encoded) [optional]</dd> 
<dt><b>--bots-access-token</b></dt> 
<dd>Authentication token for Bots (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--bots-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for Bots service [optional]</dd> 
<dt><b>--bots-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for Bots service [optional]</dd> 
<dt><b>--bots-credential-helper</b></dt> 
<dd>Credential helper executable for Bots service [optional]</dd> 
<dt><b>--bots-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for Bots service [optional]</dd> 
<dt><b>--bots-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for Bots service [optional]</dd> 
<dt><b>--bots-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for Bots service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--bots-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for Bots service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--bots-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for Bots service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--bots-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for Bots service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--bots-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for Bots service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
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
<dt><b>--logstream-remote</b></dt> 
<dd>URL for the LogStream service [optional]</dd> 
<dt><b>--logstream-instance</b></dt> 
<dd>Name of the LogStream instance [optional]</dd> 
<dt><b>--logstream-server-cert</b></dt> 
<dd>Server TLS certificate for LogStream (PEM-encoded) [optional]</dd> 
<dt><b>--logstream-client-key</b></dt> 
<dd>Client private TLS key for LogStream (PEM-encoded) [optional]</dd> 
<dt><b>--logstream-client-cert</b></dt> 
<dd>Client TLS certificate for LogStream (PEM-encoded) [optional]</dd> 
<dt><b>--logstream-access-token</b></dt> 
<dd>Authentication token for LogStream (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--logstream-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for LogStream service [optional]</dd> 
<dt><b>--logstream-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for LogStream service [optional]</dd> 
<dt><b>--logstream-credential-helper</b></dt> 
<dd>Credential helper executable for LogStream service [optional]</dd> 
<dt><b>--logstream-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for LogStream service [optional]</dd> 
<dt><b>--logstream-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for LogStream service [optional]</dd> 
<dt><b>--logstream-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for LogStream service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--logstream-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for LogStream service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--logstream-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for LogStream service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--logstream-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for LogStream service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--logstream-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for LogStream service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--ra-remote</b></dt> 
<dd>URL for the Asset service [optional]</dd> 
<dt><b>--ra-instance</b></dt> 
<dd>Name of the Asset instance [optional]</dd> 
<dt><b>--ra-server-cert</b></dt> 
<dd>Server TLS certificate for Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-client-key</b></dt> 
<dd>Client private TLS key for Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-client-cert</b></dt> 
<dd>Client TLS certificate for Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-access-token</b></dt> 
<dd>Authentication token for Asset (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--ra-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for Asset service [optional]</dd> 
<dt><b>--ra-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for Asset service [optional]</dd> 
<dt><b>--ra-credential-helper</b></dt> 
<dd>Credential helper executable for Asset service [optional]</dd> 
<dt><b>--ra-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for Asset service [optional]</dd> 
<dt><b>--ra-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for Asset service [optional]</dd> 
<dt><b>--ra-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for Asset service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--ra-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for Asset service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--ra-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for Asset service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--ra-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for Asset service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--ra-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for Asset service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--max-wait-time</b></dt> 
<dd>Sets the maximum amount of time in seconds between worker polling the Bots service. [optional, default = 60]</dd> 
<dt><b>--graceful-shutdown-timeout</b></dt> 
<dd>Sets the amount of time in seconds to wait for ongoing executions to finish during a graceful shutdown, before escalating to a forceful shutdown. If not provided, ongoing executions will run to completion during graceful shutdown. [optional]</dd> 
<dt><b>--preserve-update-bot-session</b></dt> 
<dd>When an execution is completed, the previous UpdateBotSession RPC will be preserved. If not provided, the previous RPC will be cancelled. [optional, default = false]</dd> 
<dt><b>--runner-use-job-instance</b></dt> 
<dd>When set, parse the lease ID at the last '/' separator and use the prefix as the instance name for runner CAS and asset connections. [optional, default = false]</dd> 
<dt><b>--buildbox-run</b></dt> 
<dd>Absolute path to runner executable [required]</dd> 
<dt><b>--runner-arg</b></dt> 
<dd>Arguments to pass buildbox-run when the worker runs a job This can be useful if the buildbox-run implementation you're using supports non-standard options [optional]</dd> 
<dt><b>--platform</b></dt> 
<dd>Add a key-value pair to the 'Platform' message the worker sends to the server (see the Remote Workers API specification for keys and values you can use) format is <b>--platform</b> KEY=VALUE [optional]</dd> 
<dt><b>--metrics-mode</b></dt> 
<dd>format is <b>--metrics-mode</b>=<i>MODE</i> where 'MODE' is one of: udp://&lt;hostname&gt;:&lt;port&gt; file:///path/to/file stderr [optional]</dd> 
<dt><b>--metrics-publish-interval</b></dt> 
<dd>Metrics publishing interval [optional]</dd> 
<dt><b>--metrics-statsd-format</b></dt> 
<dd>if set to any value, the format used by statsd publisher, when tagging is set. Supports 'influx', 'graphite' and 'dog', defaults to 'influx' [optional, default = &quot;influx&quot;]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log verbosity level [optional, default = &quot;info&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to debug [optional]</dd> 
<dt><b>--log-directory</b></dt> 
<dd>Write logs to this directory with filenames '&lt;program name&gt;.&lt;hostname&gt;.&lt;user name&gt;.log.&lt;severity level&gt;.&lt;date&gt;.&lt;time&gt;.&lt;pid&gt;' [optional, default = &quot;&quot;]</dd> 
<dt><b>--config-file</b></dt> 
<dd>Absolute path to config file [optional, default = &quot;&quot;]</dd> 
<dt>BOT Id</dt> 
<dd>POSITIONAL [optional]</dd>
</dl>
