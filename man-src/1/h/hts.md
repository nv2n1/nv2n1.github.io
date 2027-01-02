---
title: "hts(1)"
name: "hts"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hts/"
description: "hts – httptunnel server"
---

<p>hts – httptunnel server</p> <h2>SYNOPSIS</h2>
<pre><code>hts [options] [host:][port]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>hts</b> command.</p>
<p><b>hts</b> listens for incoming httptunnel connections at PORT (default port is 8888), and optionally binds to ip address HOST. When a connection is made, I/O is redirected to the destination specified by the --device, --forward-port or --stdin-stdout switch.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c, --content-length BYTES</b></dt> 
<dd>use HTTP PUT requests of BYTES size (k, M, and G postfixes recognized)</dd> 
<dt><b>-d, --device DEVICE</b></dt> 
<dd>use DEVICE for input and output</dd> 
<dt><b>-F, --forward-port HOST:PORT</b></dt> 
<dd>connect to PORT at HOST and use it for input and output</dd> 
<dt><b>-k, --keep-alive SECONDS</b></dt> 
<dd>send keepalive bytes every SECONDS seconds (default is 5)</dd> 
<dt><b>-M, --max-connection-age SEC</b></dt> 
<dd>maximum time a connection will stay open is SEC seconds (default is 300)</dd> 
<dt><b>-s, --stdin-stdout</b></dt> 
<dd>use stdin/stdout for communication (implies --no-daemon)</dd> 
<dt><b>-S, --strict-content-length</b></dt> 
<dd>always write Content-Length bytes in requests</dd> 
<dt><b>-V, --version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-w, --no-daemon</b></dt> 
<dd>don't fork into the background</dd> 
<dt><b>-p, --pid-file LOCATION</b></dt> 
<dd>write a PID file to LOCATION</dd> 
<dt><b>-C, --chroot LOCATION</b></dt> 
<dd>chroot to LOCATION before serving clients</dd> 
<dt><b>-u, --user USER</b></dt> 
<dd>change user and group identities before serving clients  </dd>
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
