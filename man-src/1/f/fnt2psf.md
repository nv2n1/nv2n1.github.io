---
title: "fnt2psf(1)"
name: "fnt2psf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fnt2psf/"
description: "fnt2psf – Convert a Windows font-resource file to PSF format"
---

<p>fnt2psf – Convert a Windows font-resource file to PSF format</p> <h2>SYNOPSIS</h2>
<pre><code>fnt2psf [--codepage=page] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>fnt2psf converts a Windows font-resource file (.FNT) to PSF format. A warning is displayed if the file is not monospaced, but the conversion will go ahead anyway.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--psf1</b></dt> 
<dd>Force output in the PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force output in the PSF2 format (default).</dd> 
<dt><b>--codepage=page</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. See psfpages(1) for a list of valid codepage names. If this option is not supplied, the program will assume codepage 437 for fonts in the &quot;OEM&quot; character set, and 1252 for fonts in the &quot;ANSI&quot; character set.</dd>
</dl> <h2>SEE ALSO</h2>
<p>psf2raw(1), mda2psf(1), psfpages(1), fnt2vfont(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
