---
title: "bntrackd(1)"
name: "bntrackd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bntrackd/"
description: "bnproxy – bnetd tracking daemon"
---

<p>bnproxy – bnetd tracking daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bntrackd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>bntrackd</b> is a simple daemon which will listen for UDP announcement packets sent by <b>bnetd</b>(1) servers. The list of servers and their statistics is written to a text file an optionally processed by an external program. A <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) script is provided which processes this information to produce an HTML document suitable for display on the web.</p>
<p><b>bnetd</b>(1) servers must be configured to report to tracking servers. The <b>bnetd.conf</b>(5) file allows for multiple tracking servers to be listed separated by commas. The master server is track.bnetd.org. Please consider including that server in your configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c --command</b></dt> 
<dd>Run the specified command after writing server information to <i>outfile</i>. If this option is not specified, the command &quot;scripts/process.pl&quot; is executed from the directory that <b>bntrackd</b> was started. If an empty string is provided for <i>command</i>, no command will be executed.</dd> 
<dt><b>-e --expire</b></dt> 
<dd>Set the period of time in seconds to keep server information without receiving new updates. If this option is not specified, 600 seconds is used.</dd> 
<dt><b>-d --debug</b></dt> 
<dd>Place additional informational messages in the event log.</dd> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-l --logfile</b></dt> 
<dd>Put the event log messages into the specified file. If this option is not specified, the file &quot;logs/bntrackd.log&quot; will be written from the directory that <b>bntrackd</b> was started. If an empty string is provided for <i>logfile</i>, no event messages will be written.</dd> 
<dt><b>-o --outfile</b></dt> 
<dd>Put the server information into the specified file <i>outfile</i>..</dd> 
<dt><b>-p --port</b></dt> 
<dd>Listen for announcements on the specified UDP port number. If this option is not specified, the port number defaults to 6114.</dd> 
<dt><b>-P --pidfile</b></dt> 
<dd>Record the process ID of the tracking daemon in the specified file. If this option is not specified, this information is not written to any file.</dd> 
<dt><b>-u --update</b></dt> 
<dd>Set the period of time in seconds between updates of the <i>outfile</i>. If this option is not specified, 150 seconds is used.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Causes <b>bntrackd</b> to print its version number and exit.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>The current version is available at:</dt> 

</dl>

<p><i>http://www.bnetd.org/</i></p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Ross Combs (<i>ross@bnetd.org</i>)</p>
