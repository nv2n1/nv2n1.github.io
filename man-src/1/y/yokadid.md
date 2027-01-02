---
title: "yokadid(1)"
name: "yokadid"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yokadid/"
description: "yokadid – commandline todo system"
---

<p>yokadid – commandline todo system</p> <h2>SYNOPSIS</h2>
<pre><code>yokadid [options]...</code></pre><h2>DESCRIPTION</h2>
<p><b>yokadid</b> is a Yokadi daemon that remind you due tasks. If you want to be automatically reminded of due tasks, you can use the Yokadi daemon. The Yokadi daemon can be launched via desktop autostart services.</p>
<p>In most desktop environments, you just need to create a symbolic link to yokadid (or a shell script that calls it) in $HOME/.config/autostart/.</p>
<p>ln -s `which yokadid` $HOME/.config/autostart/</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>--datadir=&lt;DIR&gt;</b></dt> 
<dd>Database directory.</dd> 
<dt><b>-k, --kill</b></dt> 
<dd>Kill Yokadi Daemon (you can specify database with -db if you run multiple Yokadid).</dd> 
<dt><b>-f, --foreground</b></dt> 
<dd>Don't fork background. Useful for debug.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>yokadi</b>(1).</p> <h2>SEE ALSO</h2>
<p>Website: http://yokadi.github.io</p>
<p>Mailing List: http://sequanux.org/cgi-bin/mailman/listinfo/ml-yokadi</p> <h2>AUTHOR</h2>
<p>yokadi was written by Aurélien Gâteau &lt;mail@agateau.com&gt; and Sébastien Renard &lt;sebastien.renard@digitalfox.org&gt;.</p>
<p>This manual page was written by Kartik Mistry &lt;kartik@debian.org&gt;, for the Debian project (and may be used by others).</p>
