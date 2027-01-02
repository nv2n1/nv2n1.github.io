---
title: "wf_dump_entries(1)"
name: "wf_dump_entries"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wf_dump_entries/"
description: "wf_dump_entries – Tool to dump the entries from the wforce stats DBs to stdout or a file"
---

<p>wf_dump_entries – Tool to dump the entries from the wforce stats DBs to stdout or a file</p> <h2>SYNOPSIS</h2>
<pre><code>wf_dump_entries [-u,--uri wforce uri] [-l,--local-addr address] [-p,--local-port port] [-w,--wforce-pwd password] [-f,--filename file] [-h,--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>wf_dump_entries</b> connects to the specified wforce server, and asks it to send a dump of all the stats DBs to itself over TCP/IP. It then sends the results to stdout or a file.</p>
<p><b>wf_dump_entries</b> firstly acts as a TCP client, connecting to wforce and invoking the 'dumpEntries' command. Then it acts as a server, receiving the dumped entries, and printing them to stdout or to a file.</p> <h2>SCOPE</h2>
<p><b>wf_dump_entries</b> requires a running wforce daemon to connect to.</p> <h2>OPTIONS</h2>
<p>-u <b>URI</b> : Provides the URI of the wforce daemon, ideally without a path or query. For example: <i></i> &lt;http://127.0.0.1:8084/&gt;. The query &quot;?command=dumpEntries&quot; will be appended to the command if the URI does not end with &quot;dumpEntries&quot;.</p>
<p>-w,--wforce-pwd <b>PASSWORD</b> : The password to use for basic authentication to wforce.</p>
<p>-l,--local-addr <b>IP ADDRESS</b> : The IP address to use to send the entries to. This must be a configured IP address on the localhost. The wf_dump_entries program will listen on this IP address.</p>
<p>-p,--local-port <b>PORT</b> : The port number to use when sending the entries. The wf_dump_entries program will listen on this port.</p>
<p>-f,--filename <b>FILENAME</b> : Send the dumped entries to the specified file instead of stdout.</p>
<p>-h,--help : Display a helpful message and exit.</p> <h2>SEE ALSO</h2>
<p>wforce(1)</p> <h2>AUTHOR</h2>
<p>Open-Xchange 2020</p>
