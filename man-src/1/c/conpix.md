---
title: "conpix(1)"
name: "conpix"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conpix/"
description: "conpix – AME"
---

<p>conpix – AME</p> <h2>SYNOPSIS</h2>
<pre><code>conpix [-vnpr][-asmd constant][-l num] file.fits ...</code></pre><h2>DESCRIPTION</h2>
<p>Operate on all pixels of a FITS or IRAF image file</p>
<dl> 
 
<dd>or : conpix [-vnpr][-asmd constant][-l num] @filelist <b>-a</b>: add constant to all pixels (g=noise) <b>-d</b>: divide all pixels by constant <b>-g</b>: Gaussian noise from each pixel <b>-i</b>: logging interval (default = 10) <b>-l</b>: log10 of each pixel <b>-m</b>: multiply all pixels by constant <b>-n</b>: write new file, else overwrite <b>-r</b>: square root of each pixel <b>-s</b>: subtract constant from all pixels <b>-v</b>: verbose</dd>
</dl>
