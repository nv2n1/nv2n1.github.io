---
title: "mtime(1)"
name: "mtime"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtime/"
description: "fsize, mtime – print file information"
---

<p>fsize, mtime – print file information</p> <h2>SYNOPSIS</h2>
<p>fsize file ...</p><p>mtime file ...</p><h2>DESCRIPTION</h2>
<p><i>Fsize</i> prints the name and size of each of the files.</p>
<p><i>Mtime</i> prints the name and modification time (in seconds since the epoch) of each of the files.</p> <h2>SOURCE</h2>
<p><b>/src/cmd/fsize.c</b> <br/> <b>/src/cmd/mtime.c</b></p> <h2>BUGS</h2>
<p>The output formats of the two programs are different.</p>
