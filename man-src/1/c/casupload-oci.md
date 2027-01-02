---
title: "casupload-oci(1)"
name: "casupload-oci"
section: "1"
letter: "c"
url: "/docs/linux/man/1-casupload-oci/"
description: "casupload-oci – casupload-oci"
---

<p>casupload-oci – casupload-oci</p> <h2>SYNOPSIS</h2>
<pre><code>casupload-oci</code></pre><h2>DESCRIPTION</h2>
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
<dt><b>--output-digest-file</b></dt> 
<dd>Write output root digest to the file in the form &quot;&lt;HASH&gt;/&lt;SIZE_BYTES&gt;&quot; [optional]</dd> 
<dt><b>--output-tree-digest-file</b></dt> 
<dd>Write output tree digest to the file in the form &quot;&lt;HASH&gt;/&lt;SIZE_BYTES&gt;&quot; [optional]</dd> 
<dt><b>--oci-auth-token-path</b></dt> 
<dd>Path to file containing Bearer token for OCI registry authentication [optional]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Default: SHA256 Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional]</dd> 
<dt><b>--num-parallel-layer-threads</b></dt> 
<dd>Set the number of parallel threads for OCI layer processing. Default: min(hardware-concurrency, 8) [optional]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional] POSITIONAL [required]</dd>
</dl>
<p>Downloads OCI/Docker container images from registries and uploads them to CAS.</p>
<p>The tool fetches container image layers from the specified OCI registry, merges them into a directory tree, and uploads the result to the Content Addressable Storage (CAS) service.</p>
<p>Example usage: casupload-oci <b>--remote</b>=<i>http</i>://localhost:50051 docker.io/alpine:latest</p>
