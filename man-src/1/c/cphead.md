---
title: "cphead(1)"
name: "cphead"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cphead/"
description: "cphead – AME"
---

<p>cphead – AME</p> <h2>SYNOPSIS</h2>
<pre><code>cphead [-v][-d dir][-p num] file1.fit ... filen.fits kw1 kw2 ... kwn</code></pre><h2>DESCRIPTION</h2>
<p>Copy FITS or IRAF header keyword values from first file to others</p>
<dl> 
 
<dd>or : cphead [-v][-d dir][-p num] file1.fit @filelist kw1 kw2 ... kwn or : cphead [-v][-d dir][-p num] file1.fit @filelist @kwlist <b>-a</b>: Replace header of 2nd file with that from first <b>-d</b>: Root directory for input files (default is cwd) <b>-h</b>: Write HISTORY line <b>-k</b>: Write CPHEAD keyword <b>-n</b>: Write a new file (add e before the extension) <b>-p</b>: Number of decimal places in numeric output <b>-v</b>: Verbose <b>-w</b>: Copy all WCS keywords</dd>
</dl>
