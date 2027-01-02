---
title: "buildbox-casd-wrap(1)"
name: "buildbox-casd-wrap"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbox-casd-wrap/"
description: "buildbox-casd-wrap – buildbox-casd-wrap"
---

<p>buildbox-casd-wrap – buildbox-casd-wrap</p> <h2>SYNOPSIS</h2>
<pre><code>buildbox-casd-wrap</code></pre><h2>DESCRIPTION</h2>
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
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional]</dd> 
<dt><b>--root</b></dt> 
<dd>Path to sandbox root directory (defaults to '/proc/PID/root' for bwrap) [optional]</dd> 
<dt><b>--socket-path</b></dt> 
<dd>Path in sandbox for buildbox-casd's UNIX socket [required]</dd> 
<dt><b>--clearenv</b></dt> 
<dd>Clear environment variables [optional, default = false]</dd> 
<dt><b>--clone-instance</b></dt> 
<dd>Clone a base instance under a new name in the nested server (format: CLONE:BASE or NAME, can be repeated) [optional]</dd> 
<dt>bwrap/userchroot command</dt> 
<dd>POSITIONAL [required]</dd>
</dl>
