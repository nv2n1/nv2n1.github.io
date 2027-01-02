---
title: "isochron-daemon(8)"
name: "isochron-daemon"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isochron-daemon/"
description: "isochron-daemon – Start an isochron program waiting for management commands"
---

<p>isochron-daemon – Start an isochron program waiting for management commands</p> <h2>SYNOPSIS</h2>
<pre><code>isochron daemon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts a long-running process that listens for connections from an isochron orchestrator. The daemon can receive further instructions from the orchestrator.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>prints the short help message and exits</dd> 
<dt>-l, --log-file &lt;PATH&gt;</dt> 
<dd>after becoming a daemon, the program can redirect its standard output and standard error to the text file specified here. Optional, defaults to /dev/null.</dd> 
<dt>-p, --pid-file &lt;PATH&gt;</dt> 
<dd>after spawning a daemon process, the main program overwrites the text file provided here with a single line containing a decimal number representing the process ID of the daemon. Optional, defaults to no PID file being created.</dd> 
<dt>-P, --stats-port &lt;NUMBER&gt;</dt> 
<dd>specify the TCP port on which the daemon program is listening for incoming connections. This socket is used for management and statistics. Optional, defaults to port 5000.</dd> 
<dt>-S, --stats-address &lt;NUMBER&gt;</dt> 
<dd>specify the IP address on which the daemon program is listening for incoming connections. This socket is used for management and statistics. Supports binding to a given network device using the address%device syntax (example: --stats-address ::%vrf0). Optional, defaults to ::, with a fallback to 0.0.0.0 if IPv6 is not available.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To start and then stop a daemon and view its log file:</p>
<dl> 
 
<dd> <pre>isochron daemon \
    --log-file isochron.log \
    --pid-file isochron.pid \
    --stats-port 5001
tail -F isochron.log &amp;
kill $(pidof tail)
kill $(cat isochron.pid)
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>isochron was written by Vladimir Oltean <a href="mailto:vladimir.oltean@nxp.com">vladimir.oltean@nxp.com</a></p> <h2>SEE ALSO</h2>
<p>isochron(8) isochron-orchestrate(1)</p> <h2>COMMENTS</h2>
<p>This man page was written using <a href="http://pandoc.org/">pandoc</a> by the same author.</p>
