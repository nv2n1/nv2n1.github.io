---
title: "trexe(1)"
name: "trexe"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trexe/"
description: "trexe – trexe"
---

<p>trexe – trexe</p> <h2>SYNOPSIS</h2>
<pre><code>trexe</code></pre><h2>DESCRIPTION</h2>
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
<dt><b>--ac-remote</b></dt> 
<dd>URL for the ActionCache service [optional]</dd> 
<dt><b>--ac-instance</b></dt> 
<dd>Name of the ActionCache instance [optional]</dd> 
<dt><b>--ac-server-cert</b></dt> 
<dd>Server TLS certificate for ActionCache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-client-key</b></dt> 
<dd>Client private TLS key for ActionCache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-client-cert</b></dt> 
<dd>Client TLS certificate for ActionCache (PEM-encoded) [optional]</dd> 
<dt><b>--ac-access-token</b></dt> 
<dd>Authentication token for ActionCache (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--ac-token-reload-interval</b></dt> 
<dd>Access token refresh timeout for ActionCache service [optional]</dd> 
<dt><b>--ac-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for ActionCache service [optional]</dd> 
<dt><b>--ac-credential-helper</b></dt> 
<dd>Credential helper executable for ActionCache service [optional]</dd> 
<dt><b>--ac-retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for ActionCache service [optional]</dd> 
<dt><b>--ac-retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for ActionCache service [optional]</dd> 
<dt><b>--ac-retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for ActionCache service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--ac-request-timeout</b></dt> 
<dd>Timeout for gRPC requests for ActionCache service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--ac-min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for ActionCache service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--ac-keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for ActionCache service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--ac-load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for ActionCache service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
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
<dt><b>--config-file</b></dt> 
<dd>Config file to specify all options in TOML. [optional]</dd> 
<dt><b>--d</b></dt> 
<dd>Download completed action outputs to this path. Leave empty for no download. [optional]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional, default = &quot;SHA256&quot;]</dd> 
<dt><b>--working-dir</b></dt> 
<dd>Path to working directory. [optional]</dd> 
<dt><b>--input-root-digest</b></dt> 
<dd>Input root digest for Action. [optional]</dd> 
<dt><b>--input-path</b></dt> 
<dd>Input path for Action. <b>--input-path=</b>&lt;path&gt; for each input. Use `local-path:remote-path[:PROPERTIES]` to map an input to a specific path remotely with optional properties. PROPERTIES is a comma-separated list of 'ro', 'rw', 'unix_mode', 'mtime' [optional]</dd> 
<dt><b>--output-path</b></dt> 
<dd>Output path to capture. <b>--output-path=</b>&lt;path&gt; for each output [optional]</dd> 
<dt><b>--output-node-properties</b></dt> 
<dd>A list of keys that indicate what additional file attributes should be captured <b>--output-node-properties=</b>&lt;name&gt; of each property [optional]</dd> 
<dt><b>--stdout-file</b></dt> 
<dd>Filepath to store stdout [optional]</dd> 
<dt><b>--stderr-file</b></dt> 
<dd>Filepath to store stderr [optional]</dd> 
<dt><b>--platform-properties</b></dt> 
<dd>The platform requirements for the execution environment <b>--platform-properties=</b>&lt;key&gt;=&lt;value&gt;,&lt;key&gt;=... for each property [optional]</dd> 
<dt><b>--environment</b></dt> 
<dd>[Deprecated] Use <b>--env</b> instead [optional]</dd> 
<dt><b>--env</b></dt> 
<dd>Environment variables to set in the running program's environment. To specify multiple ones, use `--env=K1=V1 <b>--env</b>=<i>K2=V2</i> ...` [optional]</dd> 
<dt><b>--exec-timeout</b></dt> 
<dd>The timeout after which the execution of an Action should be killed <b>--exec-timeout=</b>&lt;seconds&gt; [optional]</dd> 
<dt><b>--priority</b></dt> 
<dd>The priority (relative importance) of this action. A priority of 0 means the *default* priority <b>--priority=</b>&lt;priority&gt; [optional]</dd> 
<dt><b>--skip-cache-lookup</b></dt> 
<dd>Flag indicating that the server should not check the cache when executing an action [optional]</dd> 
<dt><b>--do-not-cache</b></dt> 
<dd>Flag indicating that ActionResults should not be cached, and duplicate Action executions will not be merged [optional]</dd> 
<dt><b>--follow-symlinks</b></dt> 
<dd>Follow symlinks when building input trees. If enabled, each input cannot be circular. Enabled by default [optional]</dd> 
<dt><b>--do-not-follow-symlinks</b></dt> 
<dd>Do not follow symlinks [optional]</dd> 
<dt><b>--correlated-invocations-id</b></dt> 
<dd>An identifier to tie multiple tool invocations together. For example, runs of foo_test, bar_test and baz_test on a post-submit of a given patch. <b>--correlated-invocations-id=</b>&lt;str&gt; [optional]</dd> 
<dt><b>--tool-invocation-id</b></dt> 
<dd>An identifier that ties multiple actions together to a final result. For example, multiple actions are required to build and run foo_test. <b>--tool-invocation-id=</b>&lt;str&gt; [optional]</dd> 
<dt><b>--action-mnemonic</b></dt> 
<dd>A brief description of the kind of action, for example CppCompile or GoLink. <b>--action-mnemonic=</b>&lt;str&gt; [optional]</dd> 
<dt><b>--target-id</b></dt> 
<dd>An identifier for the target which produced the action that trexe will send. <b>--target-id=</b>&lt;str&gt; [optional]</dd> 
<dt><b>--configuration-id</b></dt> 
<dd>An identifier for the configuration in which the target was built, to distinguish between e.g. different sets of host tools or different target platforms. <b>--configuration-id=</b>&lt;str&gt; [optional]</dd> 
<dt><b>--tool-name</b></dt> 
<dd>Additional string to append to the tool-name (trexe) sent in the metadata. Useful to append additional information about invocation e.x. python to indicate python was used--tool-name=&lt;str&gt; [optional]</dd> 
<dt><b>--tool-version</b></dt> 
<dd>Additional string to append to the tool-version (e.x. 0.0.1) sent in the metadata. Useful to append additional information about invocation e.x. 2.3.4 to append 2.3.4 (version of a package named intool-name) to the tool-version metadata--tool-version=&lt;str&gt; [optional]</dd> 
<dt><b>--locality-hint</b></dt> 
<dd>A hint to the scheduler about the locality of the execution. This is used to schedule the execution on a worker that is close to the data of a previous execution. This only works if the remote scheduler is BuildGrid. [optional]</dd> 
<dt><b>--salt</b></dt> 
<dd>An optional value to place the `Action` into a separate cache namespace from other instances having the same field contents--salt=&lt;str&gt; [optional]</dd> 
<dt><b>--wait</b></dt> 
<dd>Flag indicating that trexe should block until execution is complete. This is the default behavior if <b>--operation</b> is not set. [optional]</dd> 
<dt><b>--no-wait</b></dt> 
<dd>Flag indicating that trexe should _not_ block until execution is complete. If <b>--operation</b> is not set, this will cause trexe to exit with code 0 upon successful job submission and write the operation id to `stdout` in plaintext (e.g. app-cr/6283a9c6-85b2-4b03-92bd). If <b>--operation</b> is set, this will cause trexe to exit with non-zero code. This is the default if <b>--operation</b> is not set. [optional]</dd> 
<dt><b>--operation</b></dt> 
<dd>Operation ID to lookup and download outputs from (to the specified directory) if <b>-d</b> is set. [optional]</dd> 
<dt><b>--cancel</b></dt> 
<dd>Cancels the specified operation. Requires <b>--operation</b>. [optional]</dd> 
<dt><b>--result-metadata-file</b></dt> 
<dd>The metadata of trexe execution in JSON will be written into this file [optional]</dd> 
<dt><b>--action-result-json</b></dt> 
<dd>The full action result in JSON will be written into this file [optional]</dd> 
<dt><b>--cache-only</b></dt> 
<dd>If not already cached, execute the action in a local BuildBox runner, caching the result [optional]</dd> 
<dt><b>--buildbox-run</b></dt> 
<dd>Runner command for local execution [optional]</dd> 
<dt><b>--runner-arg</b></dt> 
<dd>Arguments to pass to buildbox-run for local execution This can be useful if the buildbox-run implementation you're using supports non-standard options [optional]</dd> 
<dt><b>--log-progress</b></dt> 
<dd>Enables progress logging[optional] [optional]</dd> 
<dt><b>--stream-logs</b></dt> 
<dd>Enables live streaming of the remote command's stdout/stderr to the local stdout/stderr. [optional]</dd> 
<dt><b>--use-localcas</b></dt> 
<dd>Use the LocalCAS API for CAS requests. This requires connecting to buildbox-casd. [optional]</dd> 
<dt><b>--localcas-skip-upload</b></dt> 
<dd>Skip uploading to the remote CAS when using the LocalCAS API. This has no effect if `--use-localcas` isn't set. [optional]</dd> 
<dt><b>--num-digest-threads</b></dt> 
<dd>The number of threads to hash files to digests. Default=min(hardware-concurrency,16) [optional]</dd> 
<dt><b>--num-io-threads</b></dt> 
<dd>The number of threads for proxy CAS instances to upload or download blobs from/to remote CAS. For now, only upload is parallelized.Default=min(hardware-concurrency*2,32) [optional]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd> 
<dt>Command to remote</dt> 
<dd>POSITIONAL [optional]</dd> 
<dt><b>--metrics-mode</b></dt> 
<dd>Metrics Mode: <b>--metrics-mode</b>=<i>MODE</i> - options for MODE are udp://&lt;hostname&gt;:&lt;port&gt; file:///path/to/file stderr [optional]</dd> 
<dt><b>--metrics-publish-interval</b></dt> 
<dd>Metrics publishing interval [optional]</dd> 
<dt><b>--metrics-prefix</b></dt> 
<dd>Prefix of metric names [optional]</dd>
</dl>
