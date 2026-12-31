---

title: "curvecpprintkey(1)"
name: "curvecpprintkey"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curvecpprintkey/"
description: "CurveCP – Message-handling programs"
---

<p>CurveCP – Message-handling programs</p> <h2>SYNOPSIS</h2>
<pre><code>curvecpmakekey [keydir]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>CurveCP</b> commands.</p>
<p>A traditional UNIX-style server such as ftpd handles just one network connection, reading input from stdin and writing output to stdout. A &quot;superserver&quot; such as inetd or tcpserver listens for network connections and starts a separate server process for each connection.</p>
<p><b>curvecpprintkey</b> prints ascii version of binary keys needed for <b>curvecpclient</b> and <b>curvecpserver</b> and created using <b>curvecpmakekey</b> command before.</p> <h2>OPTIONS</h2>
<p>How to use <b>curvecpprintkey</b>:</p>
<dl> 
<dt><b>keydir</b> </dt> 
<dd>a directory where <b>CurveCP</b> binary keys were created.</dd>
</dl> <h2>SEE ALSO</h2>
<p>curvecpserver (1), curvecpclient (1), curvecpmakekey (1), inetd (8), tcpserver (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sergiusz Pawlowicz debian@pawlowicz.name for the <b>Debian</b> system (and may be used by others). The source of this page is a webpage https://curvecp.org/ . Permission is granted to copy, distribute and/or modify this document under public domain.</p>

<p>This manual page was rewritten for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
