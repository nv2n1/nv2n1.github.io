---
title: "psfjoin(1)"
name: "psfjoin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psfjoin/"
description: "psfjoin – Concatenate multiple PC Screen Font files"
---

<p>psfjoin – Concatenate multiple PC Screen Font files</p> <h2>SYNOPSIS</h2>
<pre><code>psfjoin [--psf1] [--psf2] INPUTFILE [INPUTFILE ...] OUTPUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>psfjoin concatenates one or more PSF files. The files in question must all have the same character size. Characters from fonts other than the first have their Unicode mappings ignored. This program was intended for use in generating 512-character PSF1 files, where the second 256 characters have the same meaning as the first but are drawn in a different style.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--psf1</b></dt> 
<dd>Force output in the PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force output in the PSF2 format.</dd>
</dl> <h2>SEE ALSO</h2>
<p>psfmerge(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
