---
title: "kdc2jpeg(1)"
name: "kdc2jpeg"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdc2jpeg/"
description: "kdc2jpeg – convert Kodac kdc files to jpeg"
---

<p>kdc2jpeg – convert Kodac kdc files to jpeg</p> <h2>SYNOPSIS</h2>
<pre><code>kdc2jpeg [ global-options ] inputfile [local-options -o outputfile1 ]
[ local-options -o outputfile2 ] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>kdc2jpeg</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>kdc2jpeg</b> is a program that converts Kodac kdc files to jpeg with attention to aspect ratio, accurate scaling, contrast adjustment, gamma correction and image rotation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w #</b></dt> 
<dd>output image width</dd> 
<dt><b>-h #</b></dt> 
<dd>output image height</dd> 
<dt><b>-g #</b></dt> 
<dd>absolute gamma correction</dd> 
<dt><b>+g #</b></dt> 
<dd>relative gamma correction</dd> 
<dt><b>-G</b></dt> 
<dd>no grain reduction (default)</dd> 
<dt><b>+G</b></dt> 
<dd>reduce graininess</dd> 
<dt><b>+GG</b></dt> 
<dd>reduce graininess (extra)</dd> 
<dt><b>+e</b></dt> 
<dd>normal contrast enhancement (default)</dd> 
<dt><b>+E #</b></dt> 
<dd>advanced contrast enhancement</dd> 
<dt><b>-e</b></dt> 
<dd>no contrast enhancement</dd> 
<dt><b>-W wht</b></dt> 
<dd>colour of light source</dd> 
<dt><b>+s</b></dt> 
<dd>square pixels (default)</dd> 
<dt><b>-s</b></dt> 
<dd>allow non-square pixels</dd> 
<dt><b>+f</b></dt> 
<dd>fast processing</dd> 
<dt><b>-f</b></dt> 
<dd>slow processing, high quality (default)</dd> 
<dt><b>+p</b></dt> 
<dd>crop image if necessary to fit width and height (default)</dd> 
<dt><b>-p</b></dt> 
<dd>no cropping, width and height are maximums</dd> 
<dt><b>-R</b></dt> 
<dd>don't rotate image (default)</dd> 
<dt><b>+R</b></dt> 
<dd>rotate image clockwise</dd> 
<dt><b>+B</b></dt> 
<dd>rotate image counter-clockwise</dd> 
<dt><b>-C</b></dt> 
<dd>copy note copyright in output file</dd> 
<dt><b>-q #</b></dt> 
<dd>JPEG quality setting (0 to 100, default is 75)</dd> 
<dt><b>+P</b></dt> 
<dd>create progressive JPEG file</dd>
</dl> <h2>SEE ALSO</h2>
<p>kdc2jpeg(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Martin Wuertele &lt;maxx@wuertele.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
