---
title: "hsdump(1)"
name: "hsdump"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hsdump/"
description: "hsdump – Dumps the handlespace of a RSerPool Registrar."
---

<p><code>hsdump</code> – Dumps the handlespace of a RSerPool Registrar.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hsdump</code></td> <td>[<code>-address:port</code>] [<code>-cspserver=address:port</code>] [<code>-cspinterval=milliseconds</code>] [<code>-logappend=filename</code>] [<code>-logcolor=on|off</code>] [<code>-logfile=filename</code>] [<code>-loglevel=0-9</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>hsdump</code> dumps the handlespace of a Reliable Server Pooling (RSerPool) Registrar (PR). For this purpose, it claims to be a peer registrar and requests the handlespace via ENRP. Handle with care!</p> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt>address:port</dt> 
<dd>The ENRP address and port of the target registrar.</dd> 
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
<p><code>hsdump</code> uses the environment variables CSP_SERVER and CSP_INTERVAL to define a CSP server to send reports to in the specified interval.</p> <h2>DIAGNOSTICS</h2>
<p>If loglevel&gt;0, log messages will be printed to stdout or into a specified log file.</p> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
