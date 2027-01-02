---
title: "cspmonitor(1)"
name: "cspmonitor"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cspmonitor/"
description: "cspmonitor – CSP server for monitoring RSerPool components"
---

<p><code>cspmonitor</code> – CSP server for monitoring RSerPool components</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cspmonitor</code></td> <td>[<code>-localaddress=address:port</code>] [<code>-updateinterval=milliseconds</code>] [<code>-purgeinterval=milliseconds</code>] [<code>-compact</code>] [<code>-full</code>] [<code>-maxpr=PRs</code>] [<code>-maxpe=PEs</code>] [<code>-maxpu=PUs</code>] [<code>-maxlocationsize=characters</code>] [<code>-logappend=filename</code>] [<code>-logcolor=on|off</code>] [<code>-logfile=filename</code>] [<code>-loglevel=0-9</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>cspmonitor</code> is a simple simple Component Status Protocol (CSP) monitor server. It receives status messages from components via UDP and prints them on the screen. This program is useful to keep an overview of running RSerPool components.</p> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt><code>-localaddress=address:port</code></dt> 
<dd>Sets the local UDP socket address and port number. By default, it listens on all addresses, port 2960.</dd> 
<dt><code>-updateinterval=milliseconds</code></dt> 
<dd>Sets the update interval in milliseconds. Default: 1000.</dd> 
<dt><code>-purgeinterval=milliseconds</code></dt> 
<dd>Sets the purge interval in milliseconds. Default: 30000.</dd> 
<dt><code>-compact</code></dt> 
<dd>Turns on compact status display mode.</dd> 
<dt><code>-full</code></dt> 
<dd>Turns on full status display mode (default).</dd> 
<dt><code>-maxpr=PRs</code></dt> 
<dd>Limits the number of PRs to be displayed to the given number.</dd> 
<dt><code>-maxpr=PEs</code></dt> 
<dd>Limits the number of PEs to be displayed to the given number.</dd> 
<dt><code>-maxpr=PUs</code></dt> 
<dd>Limits the number of PUs to be displayed to the given number.</dd> 
<dt><code>-maxlocationsize=characters</code></dt> 
<dd>Limits the location string size to the given number of characters.</dd> 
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
<p><code>cspmonitor</code> uses the environment variables CSP_SERVER and CSP_INTERVAL to define a CSP server to send reports to in the specified interval.</p> <h2>DIAGNOSTICS</h2>
<p>If loglevel&gt;0, log messages will be printed to stdout or into a specified log file.</p> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
