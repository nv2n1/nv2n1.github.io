---
title: "jh_exec(1)"
name: "jh_exec"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_exec/"
description: "jh_exec – make jar files in PATH executable"
---

<p>jh_exec – make jar files in PATH executable</p> <h2>SYNOPSIS</h2>
<pre><code>jh_exec [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>jh_exec</b> will scan package directories for jars in the paths, or symlinks to jar from the paths, and ensure that they have been set executable if necessary.</p>
<p>Note that executable jar files requires <b>jarwrapper</b>(1). Please see the tutorials in /usr/share/doc/javahelper for more information.</p> <h2>OPTIONS</h2>
<p><b>jh_exec</b> accepts the shared debhelper options documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
