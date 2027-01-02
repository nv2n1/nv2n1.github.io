---
title: "mrtg-apache(1)"
name: "mrtg-apache"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-apache/"
description: "mrtg-apache – Returns the number of hits to a Apache web site"
---

<p>mrtg-apache – Returns the number of hits to a Apache web site</p> <h2>SYNOPSIS</h2>
<pre><code>mrtg-apache &lt;host name&gt; [-p port] [-m multiplier]</code></pre><h2>DESCRIPTION</h2>
<p>mrtg-apache uses the server-info capability (mod_info) of Apache to determine the number of hits to a web server. The output is written in a form useful as input for the mrtg utility.</p>
<p>&lt;host name&gt; is the name of the Apache host to contact.</p>
<p><b>-p</b> is the port number to use. Default is 80.</p>
<p><b>-m</b> is the multiplier to be used in the output. For example, with a multiplier of 100, if Apache returns 20 accesses, the output will be 2000.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1)</p> <h2>AUTHOR</h2>
<p>mrtg-apache was written by Randolph Chung &lt;tausq@debian.org&gt;.</p> <h2>HISTORY</h2>
<p>This document first appeared with mrtgutils-0.1</p>
