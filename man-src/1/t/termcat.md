---
title: "termcat(1)"
name: "termcat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-termcat/"
description: "termcat – convert and/or join ttyrec recordings"
---

<p>termcat – convert and/or join ttyrec recordings</p> <h2>SYNOPSIS</h2>
<pre><code>termcat file1 [file2] ... outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>Termcat</b> takes all the input recordings, concatenates them together then writes to the target file in a format you choose.</p>
<p>For example:</p>

<p>termcat 1.nh.gz 2.ttyrec.bz2 combined.ttyrec.bz2</p><p>termcat telnet://towel.blinkenlights.nl starwars.ttyrec.bz2</p> <p>Note that unlike <b>cat</b>, the last file is output, not one of components. If you really want to send ttyrec data to stdout, use &quot;-&quot;.</p> <h2>SEE ALSO</h2>
<p><b>termrec</b>(1), <b>termplay</b>(1), <b>termtime</b>(1).</p>
