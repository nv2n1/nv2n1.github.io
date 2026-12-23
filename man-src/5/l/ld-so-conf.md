---
title: "ld.so.conf(5)"
name: "ld-so-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-ld-so-conf/"
description: "ld.so.conf – ld.so configuration file"
---

<p>ld.so.conf – ld.so configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ld.so.conf</code></pre><h2>DESCRIPTION</h2>
<p>This file contains a list of directories, one per line, in which to search for libraries.</p>
<p>The file is parsed by <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8) and the results stored in <i>/etc/ld.so.cache</i>.</p> <h3>Directives</h3>
<p>The syntax allows lines to start with the keyword <b>include</b> followed by a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern. Files matching that pattern will be processed as if their contents were included at that point.</p> <h2>FILES</h2>
<p><i>/etc/ld.so.conf</i></p> <h2>EXAMPLES</h2>
<p>Example config file:</p>

<pre>/lib
/usr/lib
/usr/local/lib
include /etc/ld.so.conf.d/*.conf
</pre><h2>SEE ALSO</h2>
<p><b>ld.so</b>(8), <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)</p>
