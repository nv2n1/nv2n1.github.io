---
title: "buildbox-casd(1)"
name: "buildbox-casd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbox-casd/"
description: "buildbox-casd – buildbox-casd"
---

<p>buildbox-casd – buildbox-casd</p> <h2>SYNOPSIS</h2>
<pre><code>buildbox-casd</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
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
<dt><b>--server-instance</b></dt> 
<dd>[Deprecated] Use <b>--local-server-instance</b>. [optional]</dd> 
<dt><b>--local-server-instance</b></dt> 
<dd>Create an additional local CAS server instance (useful when <b>--cas-remote</b> is specified). [optional]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Default: SHA256 Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional]</dd> 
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
<dt><b>--ra-remote</b></dt> 
<dd>URL for the Remote Asset service [optional]</dd> 
<dt><b>--ra-instance</b></dt> 
<dd>Name of the Remote Asset instance [optional]</dd> 
<dt><b>--ra-server-cert</b></dt> 
<dd>Server TLS certificate for Remote Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-client-key</b></dt> 
<dd>Client private TLS key for Remote Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-client-cert</b></dt> 
<dd>Client TLS certificate for Remote Asset (PEM-encoded) [optional]</dd> 
<dt><b>--ra-access-token</b></dt> 
<dd>Authentication token for Remote Asset (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--ra-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for Remote Asset service [optional]</dd> 
<dt><b>--ra-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for Remote Asset service [optional]</dd> 
<dt><b>--ra-credential-helper</b></dt> 
<dd>Credential helper executable for Remote Asset service [optional]</dd> 
<dt><b>--ra-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for Remote Asset service [optional]</dd> 
<dt><b>--ra-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for Remote Asset service [optional]</dd> 
<dt><b>--ra-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for Remote Asset service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--ra-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for Remote Asset service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--ra-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for Remote Asset service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--ra-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for Remote Asset service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--ra-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for Remote Asset service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--exec-remote</b></dt> 
<dd>URL for the Execution service [optional]</dd> 
<dt><b>--exec-instance</b></dt> 
<dd>Name of the Execution instance [optional]</dd> 
<dt><b>--exec-server-cert</b></dt> 
<dd>Server TLS certificate for Execution (PEM-encoded) [optional]</dd> 
<dt><b>--exec-client-key</b></dt> 
<dd>Client private TLS key for Execution (PEM-encoded) [optional]</dd> 
<dt><b>--exec-client-cert</b></dt> 
<dd>Client TLS certificate for Execution (PEM-encoded) [optional]</dd> 
<dt><b>--exec-access-token</b></dt> 
<dd>Authentication token for Execution (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--exec-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for Execution service [optional]</dd> 
<dt><b>--exec-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for Execution service [optional]</dd> 
<dt><b>--exec-credential-helper</b></dt> 
<dd>Credential helper executable for Execution service [optional]</dd> 
<dt><b>--exec-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for Execution service [optional]</dd> 
<dt><b>--exec-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for Execution service [optional]</dd> 
<dt><b>--exec-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for Execution service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--exec-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for Execution service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--exec-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for Execution service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--exec-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for Execution service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--exec-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for Execution service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--proxy-instance</b></dt> 
<dd>Name of proxy instance. Multiple values of PROXY_INSTANCE[:REMOTE_INSTANCE] can be specified. If REMOTE_INSTANCE exists, the proxy instance uses it for remote connections, overriding <b>--</b>*instance options. [optional]</dd> 
<dt><b>--bind</b></dt> 
<dd>Bind to address:port or UNIX socket in unix:path. Multiple addresses can be specified. [optional]</dd> 
<dt><b>--unix-socket-group</b></dt> 
<dd>If binding to a UNIX socket, update its group ownership [optional]</dd> 
<dt><b>--unix-socket-mode</b></dt> 
<dd>If binding to a UNIX socket, update its mode in octal format e.g. 0775 [optional]</dd> 
<dt><b>--permit-keepalive-time</b></dt> 
<dd>The minimum allowed time in seconds between keepalive pings from clients [optional]</dd> 
<dt><b>--quota-high</b></dt> 
<dd>Maximum local cache size (e.g., 50G or 2T) [optional]</dd> 
<dt><b>--quota-low</b></dt> 
<dd>Local cache size to retain on LRU expiry, either as absolute size or as percentage of `quota-high` [optional, default = &quot;50%&quot;]</dd> 
<dt><b>--reserved</b></dt> 
<dd>Reserved disk space (headroom left when `quota-high` gets automatically reduced) [optional, default = &quot;2G&quot;]</dd> 
<dt><b>--protect-session-blobs</b></dt> 
<dd>Do not expire blobs created or used in the current session [optional, default = false]</dd> 
<dt><b>--fail-fast-during-cleanup</b></dt> 
<dd>Immediately reject write requests with RESOURCE_EXHAUSTED when LRU cleanup is in progress [optional, default = false]</dd> 
<dt><b>--buildbox-run</b></dt> 
<dd>Absolute path to runner executable to enable the local execution service [optional]</dd> 
<dt><b>--runner-arg</b></dt> 
<dd>Arguments to pass buildbox-run when buildbox-casd runs a job [optional]</dd> 
<dt><b>--jobs</b></dt> 
<dd>Maximum number of jobs to run concurrently for local execution [optional, default = 4]</dd> 
<dt><b>--exec-hybrid-queue-limit</b></dt> 
<dd>Maximum queue length for local execution in proxy instance [optional]</dd> 
<dt><b>--exec-fallback-to-local</b></dt> 
<dd>Fallback to local execution if the remote server is unable to schedule the clients request (e.g. due to service throttling). Fallback executions are excluded from the <b>--exec-hybrid-queue-limit</b> value. Requires that <b>--buildbox-run</b> is set. [optional, default = false]</dd> 
<dt><b>--cache-failures</b></dt> 
<dd>Cache local actions with non-zero exit code [optional, default = true]</dd> 
<dt><b>--findmissingblobs-cache-ttl</b></dt> 
<dd>Number of seconds to cache the results of FindMissingBlobs() calls when in proxy mode [optional, default = 0]</dd> 
<dt><b>--capture-allow-file-moves</b></dt> 
<dd>Attempt to move files into the CAS when a LocalCAS capture request has its `move_files` flag set. This will avoid a copy only when a file is in the same filesystem as the LOCAL_CACHE directory and owned by the user that is running casd. NOTE: Only enable if clients can be trusted to not break the consistency of the storage. [optional, default = false]</dd> 
<dt><b>--metrics-mode</b></dt> 
<dd>Metrics Mode: <b>--metrics-mode</b>=<i>MODE</i> - options for MODE are udp://&lt;hostname&gt;:&lt;port&gt; file:///path/to/file stderr [optional]</dd> 
<dt><b>--metrics-publish-interval</b></dt> 
<dd>Metrics publishing interval [optional, default = 15]</dd> 
<dt><b>--metrics-prefix</b></dt> 
<dd>Prefix of metric names [optional, default = &quot;buildboxcasd&quot;]</dd> 
<dt><b>--read-only-remote</b></dt> 
<dd>Specifies if casd should update the remote CAS with local build artifacts [optional]</dd> 
<dt><b>--store-writable-objects</b></dt> 
<dd>Store object files with writable mode (644) [optional]</dd> 
<dt><b>--num-digest-threads</b></dt> 
<dd>The number of threads to hash files to digests. Default=min(hardware-concurrency,16) [optional]</dd> 
<dt><b>--num-io-threads</b></dt> 
<dd>The number of threads for proxy CAS instances to upload or download blobs from/to remote CAS. Default=min(hardware-concurrency*2,64) [optional]</dd> 
<dt><b>--shutdown-deadline</b></dt> 
<dd>Forcefully terminate pending requests the specified number of seconds after requesting shutdown (SIGINT/SIGTERM) [optional]</dd> 
<dt><b>--allow-pre-unstage-command</b></dt> 
<dd>A list of _absolute paths_ to executables that are allowed to run before staged directories are unstaged. [optional]</dd> 
<dt><b>--ac-validation-cache-ttl</b></dt> 
<dd>Number of seconds to cache the results of GetActionResult() validations when in proxy mode [optional, default = 0]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd> 
<dt>Cache path</dt> 
<dd>POSITIONAL [required]</dd>
</dl>
