---
title: "gftest(1)"
name: "gftest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gftest/"
description: "gftest – check entry type"
---

<p>gftest – check entry type</p> <h2>SYNOPSIS</h2>
<pre><code>gftest options path</code></pre><h2>DESCRIPTION</h2>
<p>Check file or directory information.</p> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a directory.</p>
<p><b>-e</b></p>
<p>returns 0 if an entry specified by <i>path</i> exists.</p>
<p><b>-f</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a regular file.</p>
<p><b>-h</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a symbolic link.</p>
<p><b>-s</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a regular file whose size is greater than 0.</p>
<p><b>-L</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a regular file and stored in the same host.</p>
<p><b>-R</b></p>
<p>returns 0 if an entry specified by <i>path</i> is a regular file and stored in a remote host.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p>
