---
title: "grml-hwinfo(1)"
name: "grml-hwinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grml-hwinfo/"
description: "grml-hwinfo – collect hardware information"
---

<p>grml-hwinfo – collect hardware information</p> <h2>SYNOPSIS</h2>
<pre><code>grml-hwinfo [-d] [-f]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>grml-hwinfo</b> command.</p>
<p><b>grml-hwinfo</b> is a program that collects information regarding hardware.</p> <h2>OPTIONS</h2>
<p><b>-d</b> Save collected data in a directory named &quot;grml-hwinfo-TIMESTAMP&quot;.</p>
<p><b>-f</b> Save collected data in a tarball named &quot;grml-hwinfo-TIMESTAMP.tar.bz2&quot;. Specify both -d and -f, as -df, to get the directory and the tarball.</p> <h2>RUNNING AS ROOT</h2>
<p>Running this program as root will make it gather additional information. This includes DMI, DDC, disk, partition tables and other data normally only available to root.</p> <h2>AUTHOR</h2>
<p>grml-hwinfo was written by Michael Prokop &lt;mika@grml.org&gt;.</p>
<p>This manual page was written by Michael Prokop &lt;mika@grml.org&gt;, for the Grml project (but may be used by others).</p>
