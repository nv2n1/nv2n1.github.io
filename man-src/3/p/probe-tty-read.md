---
title: "probe::tty.read(3)"
name: "probe-tty-read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tty-read/"
description: "probe::tty.read – called when a tty line will be read"
---

<p>probe::tty.read – called when a tty line will be read</p> <h2>SYNOPSIS</h2>
<pre><code>tty.read </code></pre><h2>VALUES</h2>
<p><i>nr</i></p>
<p>The amount of characters to be read</p>
<p><i>file_name</i></p>
<p>the file name lreated to the tty</p>
<p><i>driver_name</i></p>
<p>the driver name</p>
<p><i>buffer</i></p>
<p>the buffer that will receive the characters</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tty</i>(3stap)</p>
