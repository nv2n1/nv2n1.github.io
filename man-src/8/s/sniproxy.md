---
title: "sniproxy(8)"
name: "sniproxy"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sniproxy/"
description: "SNIProxy – transparent session based TLS and HTTP proxy"
---

<p>SNIProxy – transparent session based TLS and HTTP proxy</p>
 <h2>SYNOPSIS</h2>
<pre><code>sniproxy [ -c config ] [ -f ] [ -n file-descriptor-limit ] [ -V ]</code></pre><h2>DESCRIPTION</h2>
<p>Proxies incoming HTTP and TLS connections based on the hostname contained in the initial request of the TCP session. This enables HTTPS name-based virtual hosting to separate backend servers without installing the private key on the proxy machine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c <i>config</i></dt> 
<dd>Specify configuration file to use. The default is /etc/sniproxy.conf.  </dd> 
<dt>-f</dt> 
<dd>Do not daemonize, and run in foreground.  </dd> 
<dt>-n <i>file-descriptor-limit</i></dt> 
<dd>Specify the maximum file descriptor resource limit. SNIProxy will attempt to set the maximum file descriptor limit to the value specified.  </dd> 
<dt>-V</dt> 
<dd>Print the version of SNIProxy and exit.</dd>
</dl>
