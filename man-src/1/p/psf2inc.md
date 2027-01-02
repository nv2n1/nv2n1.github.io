---
title: "psf2inc(1)"
name: "psf2inc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2inc/"
description: "psf2inc – convert a PC Screen Font file to text"
---

<p>psf2inc – convert a PC Screen Font file to text</p> <h2>SYNOPSIS</h2>
<pre><code>psf2inc [--asm] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2inc converts a font in the .PSF format to a textual format which can be #included by a C compiler. Alternatively, it can output in an assembler syntax compatible with Digital Research's RASM86. The aim is to make it possible to embed a .PSF font in a program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--asm</b></dt> 
<dd>Output in RASM86 format.</dd> 
<dt><b>--psf1</b></dt> 
<dd>Converts the font to PSF1 format before dumping it as text.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Converts the font to PSF2 format before dumping it as text.</dd>
</dl> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
