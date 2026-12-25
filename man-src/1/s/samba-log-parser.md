---
title: "samba-log-parser(1)"
name: "samba-log-parser"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samba-log-parser/"
description: "samba-log-parser – Samba (winbind) trace parser."
---

<p>samba-log-parser – Samba (winbind) trace parser.</p>
<p>options: <br/> -h, --help show this help message and exit <br/> --traceid ID specify the traceid of the trace records <br/> --pid PID specify the pid of winbind client <br/> --breakdown breakdown the traces into per traceid files <br/> --merge-by-timestamp merge logs by timestamp <br/> --flow show the request/sub-request flow traces <br/> --flow-compact show the request/sub-request flow traces without dcerpc details</p> <h2>SYNOPSIS</h2>
<pre><code>samba-log-parser {path} [--pid=PID] [--traceid=ID]
    [--breakdown] [--merge-by-timestamp] [--flow] [--flow-compact]
  [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The samba-log-parser program parses samba winbind logs.</p> <h2>OPTIONS</h2>
<p>The following options are available to the samba-log-parser program.</p>
<p>--pid=PID</p>
<p>Display traces for winbind client with the matching PID.</p>
<p>--traceid=ID</p>
<p>Display traces with matching traceid debug header field.</p>
<p>--breakdown</p>
<p>Break down all traces to separate files in the current working directory. For each traceid, three files are created: traceid.full traceid.flow traceid.flowcompact</p>
<p>--merge-by-timestamp</p>
<p>Sort the trace lines according to the timestamp. Works with log files without traceid header field as well.</p>
<p>--flow</p>
<p>Display the request/sub-request flow.</p>
<p>--flow-compact</p>
<p>Display the request/sub-request flow without dcerpc call details.</p> <h2>EXAMPLES</h2>
<p>Show the flow traces for trace id <i>1234</i> from log file log.winbind:</p>
 <pre>	# samba-log-parser --traceid 1234 --flow /var/log/samba/log.winbind</pre> <p>Show the full traces for winbind client with PID <i>999999</i> sorted using the timestamp for log files found in the samba log directory:</p>
 <pre>	# samba-log-parser --pid 999999 --merge-by-timestamp /var/log/samba</pre> <p>Break down the traces into separate files according to traceid sorted using the timestamp for log files found in the samba log directory:</p>
 <pre>	# samba-log-parser --breakdown --merge-by-timestamp /var/log/samba</pre> <p>Sort traces using the timestamp for log files found in the samba log directory. Traces do not need to contain the traceid header field.</p>
 <pre>	# samba-log-parser --merge-by-timestamp /var/log/samba</pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
