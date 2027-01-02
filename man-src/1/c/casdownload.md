---
title: "casdownload(1)"
name: "casdownload"
section: "1"
letter: "c"
url: "/docs/linux/man/1-casdownload/"
description: "casdownload – casdownload"
---

<p>casdownload – casdownload</p> <h2>SYNOPSIS</h2>
<pre><code>casdownload</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--remote</b></dt> 
<dd>URL for the CAS service [optional]</dd> 
<dt><b>--instance</b></dt> 
<dd>Name of the CAS instance [optional]</dd> 
<dt><b>--server-cert</b></dt> 
<dd>Server TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--client-key</b></dt> 
<dd>Client private TLS key for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--client-cert</b></dt> 
<dd>Client TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--access-token</b></dt> 
<dd>Authentication token for CAS (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--token-reload-interval</b></dt> 
<dd>Access token refresh timeout for CAS service [optional]</dd> 
<dt><b>--googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for CAS service [optional]</dd> 
<dt><b>--credential-helper</b></dt> 
<dd>Credential helper executable for CAS service [optional]</dd> 
<dt><b>--retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for CAS service [optional]</dd> 
<dt><b>--retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for CAS service [optional]</dd> 
<dt><b>--retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for CAS service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--request-timeout</b></dt> 
<dd>Timeout for gRPC requests for CAS service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for CAS service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for CAS service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for CAS service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--destination-dir</b></dt> 
<dd>Directory to save downloaded data [required]</dd> 
<dt><b>--root-digest</b></dt> 
<dd>Download a tree by its root ID [optional]</dd> 
<dt><b>--tree-digest</b></dt> 
<dd>Download a tree from a single blob containing a tree message [optional]</dd> 
<dt><b>--action-digest</b></dt> 
<dd>Download the stderr, stdout, output files and directories of this digest via the ActionCache [optional]</dd> 
<dt><b>--file-digest</b></dt> 
<dd>Download a blob by its content [optional]</dd> 
<dt><b>--cas-server</b></dt> 
<dd>[Deprecated] Use <b>--remote</b> [optional]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Default: SHA256 Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd>
</dl>
<p>Download the specified digest(root/tree/action/file) into the specified directory</p>
<p>Action digest download expects that ActionCache is hosted on the same server as the CAS server.</p> <h3>Example usage:</h3>
<dl> 
 
<dd>casdownload <b>--remote</b>=<i>http</i>://localhost:50051</dd> 
 
<dd><b>--destination-dir=</b>/path/to/output <b>--root-digest</b>=<i>deafbeef</i>/123</dd>
</dl>
