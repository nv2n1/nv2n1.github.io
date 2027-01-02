---
title: "htc(1)"
name: "htc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htc/"
description: "htc – httptunnel client"
---

<p>htc – httptunnel client</p> <h2>SYNOPSIS</h2>
<pre><code>htc [options] host[:port]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>htc</b> command.</p>
<p><b>htc</b> sets up a httptunnel connection to PORT at HOST (default port is 8888). When a connection is made, I/O is redirected from the source specified by the --device, --forward-port or --stdin-stdout switch to the tunnel.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c, --content-length BYTES</b></dt> 
<dd>use HTTP PUT requests of BYTES size (k, M, and G postfixes recognized)</dd> 
<dt><b>-d, --device DEVICE</b></dt> 
<dd>use DEVICE for input and output</dd> 
<dt><b>-F, --forward-port PORT</b></dt> 
<dd>use TCP port PORT for input and output</dd> 
<dt><b>-k, --keep-alive SECONDS</b></dt> 
<dd>send keepalive bytes every SECONDS seconds (default is 5)</dd> 
<dt><b>-M, --max-connection-age SEC</b></dt> 
<dd>maximum time a connection will stay open is SEC seconds (default is 300)</dd> 
<dt><b>-S, --strict-content-length</b></dt> 
<dd>always write Content-Length bytes in requests</dd> 
<dt><b>-A, --proxy-authorization USER:PASSWORD</b></dt> 
<dd>proxy authorization</dd> 
<dt><b>-z, --proxy-authorization-file FILE</b></dt> 
<dd>proxy authorization file</dd> 
<dt><b>-B, --proxy-buffer-size BYTES</b></dt> 
<dd>assume a proxy buffer size of BYTES bytes (k, M, and G postfixes recognized)</dd> 
<dt><b>-P, --proxy HOSTNAME[:PORT]</b></dt> 
<dd>use a HTTP proxy (default port is 8080)</dd> 
<dt><b>-s, --stdin-stdout</b></dt> 
<dd>use stdin/stdout for communication (implies --no-daemon)</dd> 
<dt><b>-T, --timeout TIME</b></dt> 
<dd>timeout, in milliseconds, before sending padding to a buffering proxy</dd> 
<dt><b>-U, --user-agent STRING</b></dt> 
<dd>specify User-Agent value in HTTP requests</dd> 
<dt><b>-R, --base-uri STRING</b></dt> 
<dd>specify a base URI value for all HTTP requests (default base URI is &quot;/index.html?crap=&quot;)</dd> 
<dt><b>-V, --version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-w, --no-daemon</b></dt> 
<dd>don't fork into the background  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Start httptunnel server</dt> 
<dd><b>hts -F localhost:22 8888</b> Aat host REMOTE, set up httptunnel server to listen on port 8888 and forward to localhost:22</dd> 
<dt>Start httptunnel client</dt> 
<dd><b>htc -F 2222 -P PROXY_ADDRESS:8000 REMOTE_IP:8888</b> At host LOCAL, set up httptunnel client to forward localhost:2222 to REMOTE_IP:8888 via a local proxy at PROXY_ADDRESS:8000</dd> 
<dt>Or, if using a buffering HTTP proxy</dt> 
<dd><b>htc -F 2222 -P PROXY_ADDRESS:8000 -B 48K REMOTE_IP:8888</b></dd> 
<dt>Now you can connect through the tunnel on host LOCAL</dt> 
<dd><b>ssh ssh://localhost:2222</b>  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was contributed by Teemu Hukkanen &lt;tjhukkan@iki.fi&gt;, and was originally written for the Debian GNU/Linux system.</p>
