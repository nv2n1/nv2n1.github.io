---
title: "eventlog.cgi(1)"
name: "eventlog-cgi"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eventlog-cgi/"
description: "eventlog.cgi – CGI program to report the Xymon eventlog"
---

<p>eventlog.cgi – CGI program to report the Xymon eventlog</p> <h2>SYNOPSIS</h2>
<pre><code>eventlog.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>eventlog.cgi</b> is invoked as a CGI script via the eventlog.sh CGI wrapper. Based on the parameters it receives, it generates the Xymon event log for a period. This log shows all status changes that have occurred for all hosts and services.</p>
<p>eventlog.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p> <br/> MAXTIME (maximum minutes to go back in the log) <br/> MAXCOUNT (maximum number of events to report)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5)</p>
