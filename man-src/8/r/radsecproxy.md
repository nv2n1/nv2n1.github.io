---
title: "radsecproxy(8)"
name: "radsecproxy"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radsecproxy/"
description: "radsecproxy – a generic RADIUS proxy that provides both RADIUS UDP and TCP/TLS (RadSec) transport."
---

<p>radsecproxy – a generic RADIUS proxy that provides both RADIUS UDP and TCP/TLS (RadSec) transport.</p>
 <h2>SYNOPSIS</h2>
<pre><code>radsecproxy [-c configfile] [-d debuglevel] [-f] [-i pidfile] [-p] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>radsecproxy is a <b>generic RADIUS proxy</b> that in addition to to usual <b>RADIUS UDP</b> transport, also supports <b>TLS (RadSec)</b>. The aim is for the proxy to have sufficient features to be flexible, while at the same time to be small, efficient and easy to configure.</p>
<p>The proxy was initially made to be able to deploy <b>RadSec</b> (RADIUS over TLS) so that all RADIUS communication across network links could be done using TLS, without modifying existing RADIUS software. This can be done by running this proxy on the same host as an existing RADIUS server or client, and configure the existing client/server to talk to localhost (the proxy) rather than other clients and servers directly.</p>
<p>There are however other situations where a RADIUS proxy might be useful. Some people deploy RADIUS topologies where they want to route RADIUS messages to the right server. The nodes that do purely routing could be using a proxy. Some people may also wish to deploy a proxy on a site boundary. Since the proxy <b>supports both IPv4</b> <b>and IPv6</b>, it could also be used to allow communication in cases where some RADIUS nodes use only IPv4 and some only IPv6.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Run in foreground. <br/> By specifying this option, the proxy will run in foreground mode. That is, it won't detach. Also all logging will be done to stderr.  </dd> 
<dt><b>-d <i>debuglevel</i></b></dt> 
<dd>This specifies the debug level. It must be set to 1, 2, 3, 4 or 5, where 1 logs only serious errors, and 5 logs everything. The default is 2 which logs errors, warnings and a few informational messages.  </dd> 
<dt><b>-p</b></dt> 
<dd>Pretend <br/> The proxy reads configuration files and performs initialisation as usual, but exits prior to creating any sockets. It will return different exit codes depending on whether the configuration files are okay. This may be used to verify configuration files, and can be done while another instance is running.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>-c <i>configfile</i></b></dt> 
<dd>This option allows you to specify which config file to use. This is useful if you want to use a config file that is not in any of the default locations.  </dd> 
<dt><b>-i <i>pidfile</i></b></dt> 
<dd>This option tells the proxy to create a PID file with the specified path.  </dd>
</dl> <h2>SIGNALS</h2>
<p>The proxy generally exits on all signals. The exceptions are listed below.</p>

<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>When logging to a file, this signal forces a reopen of the log file. <br/> When using TLS or DTLS, reload certificate CRLs.  </dd> 
<dt><b>SIGPIPE</b></dt> 
<dd>This signal is ignored.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/radsecproxy.conf</b></dt> 
<dd> <p>The default configuration file.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>radsecproxy.conf(5), radsecproxy-hash(8)</p>
