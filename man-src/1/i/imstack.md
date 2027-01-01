---
title: "imstack(1)"
name: "imstack"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imstack/"
description: "imstack – AME"
---

<p>imstack – AME</p> <h2>SYNOPSIS</h2>
<pre><code>imstack [-vi][-o filename][-n num] file1.fits file2.fits ... filen.fits</code></pre><h2>DESCRIPTION</h2>
<p>Stack FITS or IRAF images into single FITS image</p>
<dl> 
 
<dd>or : imstack [-vi][-n num] @filelist <b>-i</b>: Do not put FITS header in output file <b>-n</b> num: Use each file this many times <b>-m</b>: Write IRAF multispec file <b>-o</b> name: Output filename <b>-v</b>: Verbose <b>-x</b> root: Make first file root, others extensions</dd>
</dl>
