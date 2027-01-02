---
title: "pingpongclient(1)"
name: "pingpongclient"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pingpongclient/"
description: "pingpongclient – RSerPool Client (PU) for the PingPong service"
---

<p><code>pingpongclient</code> – RSerPool Client (PU) for the PingPong service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pingpongclient</code></td> <td>[<code>-poolhandle=pool_handle</code>] [<code>-interval=milliseconds</code>] [<code>-cspinterval=milliseconds</code>] [<code>-cspserver=address:port</code>] [<code>-logappend=filename</code>] [<code>-logcolor=on|off</code>] [<code>-logfile=filename</code>] [<code>-loglevel=0-9</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pingpongclient</code> is a Reliable Server Pooling (RSerPool) pool user (PU) for the PingPong service. It is a simple example service for testing RSerPool and its failover functionalities.</p> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt><code>-poolhandle=pool_handle</code></dt> 
<dd>Sets the PH to a non-default value; otherwise, the default setting is &quot;PingPongPool&quot;.</dd> 
<dt>Service Parameters:</dt> 
<dd> <dl> 
<dt><code>-interval=milliseconds</code></dt> 
<dd>Sets the request interval in milliseconds.</dd> </dl> </dd> 
<dt>ASAP Protocol Parameters:</dt> 
<dd> <dl> 
<dt><code>-registrar=address:port</code></dt> 
<dd>Adds a static PR entry into the Registrar Table. It is possible to add multiple entries.</dd> 
<dt><code>-registrarannouncetimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP announces via multicast.</dd> 
<dt><code>-registrarconnecttimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP connection establishment.</dd> 
<dt><code>-registrarconnectmaxtrials=trials</code></dt> 
<dd>Sets the maximum number of ASAP connection establishment trials.</dd> 
<dt><code>-registrarrequesttimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP requests.</dd> 
<dt><code>-registrarresponsetimeout=milliseconds</code></dt> 
<dd>Sets the timeout for waiting to receive ASAP responses.</dd> 
<dt><code>-registrarrequestmaxtrials=trials</code></dt> 
<dd>Sets the maximum number of ASAP request trials.</dd> </dl> </dd> 
<dt>Component Status Protocol (CSP) Parameters:</dt> 
<dd> <dl> 
<dt><code>-cspinterval=milliseconds</code></dt> 
<dd>Sets the interval for the CSP status updates in milliseconds. By default, the content of the environment variable CSP_INTERVAL is used. If not defined, no CSP status reports will be sent.</dd> 
<dt><code>-cspserver=address:port</code></dt> 
<dd>Sets the address of a CSP monitor server. By default, the content of the environment variable CSP_SERVER is used. If not defined, no CSP status reports will be sent.</dd> </dl> </dd> 
<dt>Logging Parameters:</dt> 
<dd> <dl> 
<dt><code>-logappend=filename</code></dt> 
<dd>Write logging output to a file (default is stdout); output will be appended to given file.</dd> 
<dt><code>-logcolor=on|off</code></dt> 
<dd>Turns ANSI colorization of the logging output on or off.</dd> 
<dt><code>-logfile=filename</code></dt> 
<dd>Write logging output to a file (default is stdout); given file will be overwritten.</dd> 
<dt><code>-loglevel=0-9</code></dt> 
<dd>Sets the logging verbosity from 0 (none) to 9 (very verbose). It is recommended to use at least a value of 2 to see possibly important error messages and warnings.</dd> </dl> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>pingpongclient</code> uses the environment variables CSP_SERVER and CSP_INTERVAL to define a CSP server to send reports to in the specified interval.</p> <h2>DIAGNOSTICS</h2>
<p>If loglevel&gt;0, log messages will be printed to stdout or into a specified log file.</p> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
