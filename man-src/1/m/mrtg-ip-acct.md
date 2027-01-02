---
title: "mrtg-ip-acct(1)"
name: "mrtg-ip-acct"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-ip-acct/"
description: "mrtg-ip-acct – Returns the number of IP packets that have traversed a network interface"
---

<p>mrtg-ip-acct – Returns the number of IP packets that have traversed a network interface</p> <h2>SYNOPSIS</h2>
<pre><code>mrtg-ip-acct [&lt;interface name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>mrtg-ip-acct returns the number of bytes that have been received and sent on a given interface. The output is written in a form useful as input for the mrtg utility.</p>
<p>If no interface name is given, the default is eth0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1)</p> <h2>AUTHOR</h2>
<p>mrtg-apache was written by Randolph Chung &lt;tausq@debian.org&gt;.</p> <h2>HISTORY</h2>
<p>This document first appeared with mrtgutils-0.1</p>
