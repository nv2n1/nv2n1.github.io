---
title: "penlog(1)"
name: "penlog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-penlog/"
description: "penlog – pipe Apache logs to penlogd"
---

<p>penlog – pipe Apache logs to penlogd</p>
 <h2>SYNOPSIS</h2>
<pre><code>penlog server_ip server_port [my_ip]</code></pre><h2>EXAMPLE</h2>
<p>penlog lbhost:10000</p>
 <h2>DESCRIPTION</h2>
<p><i>Penlog</i> reads webserver log entries from stdin and sends them using UDP to penlogd. It is intended for Apache's &quot;reliable piped logs&quot;. To use penlog from Apache, add a command like this to the web server's httpd.conf:</p>
<p>CustomLog &quot;|/usr/local/bin/penlog somehost 10000&quot; common</p>
<p>The optional third argument is used if the server has several addresses. Penlogd uses the source address to identify the server, and it must be identical to the address configured in the command line to Pen.</p>
 <h2>SEE ALSO</h2>
<p>pen(1), penlogd(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2015 Ulric Eriksson, &lt;ulric@siag.nu&gt;.</p>
