---
title: "amcleanupdisk(8)"
name: "amcleanupdisk"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcleanupdisk/"
description: "amcleanupdisk – cleanup holding disk directory"
---

<p>amcleanupdisk – cleanup holding disk directory</p> <h2>SYNOPSIS</h2>
<pre><code>amcleanupdisk [-r] [-v] config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amcleanupdisk</b> list and/or remove invalid file from the holding disk directories.</p>
<p>This program is run by <b>amcleanup</b>.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>Remove invalid file from holding disk.</p>
<p><b>-v</b></p>
<p>Generate verbose output.</p> <h2>EXAMPLES</h2>
<p>This example runs the Amanda holding disk cleanup process.</p>
<pre>% amcleanupdisk daily -v -r</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcleanup/">amcleanup</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
