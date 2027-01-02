---
title: "outputstreamer(1)"
name: "outputstreamer"
section: "1"
letter: "o"
url: "/docs/linux/man/1-outputstreamer/"
description: "outputstreamer – outputstreamer"
---

<p>outputstreamer – outputstreamer</p> <h2>SYNOPSIS</h2>
<pre><code>outputstreamer</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--resource-name</b></dt> 
<dd>LogStream write resource name. If not provided, creates one calling CreateLogStream() [optional]</dd> 
<dt><b>--resource-parent</b></dt> 
<dd>The parent resource name given to CreateLogStream() [optional, default = &quot;&quot;]</dd> 
<dt><b>--file</b></dt> 
<dd>File to stream (if not specified, stdin) [optional]</dd> 
<dt><b>--follow</b></dt> 
<dd>Read file and stream changes until signaled to exit. (Only with <b>--file</b>.) [optional]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd> 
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
<dt><b>--logstream-server</b></dt> 
<dd>[Deprecated] Use <b>--remote</b> instead [optional]</dd>
</dl>
