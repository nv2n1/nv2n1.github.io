---
title: "wof2psf(1)"
name: "wof2psf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wof2psf/"
description: "wof2psf – Convert a Hercules WriteOn font to PC Screen Font format"
---

<p>wof2psf – Convert a Hercules WriteOn font to PC Screen Font format</p> <h2>SYNOPSIS</h2>
<pre><code>wof2psf [--codepage=page] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>wof2psf converts a font in the Hercules WriteOn format to PSF.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--psf1</b></dt> 
<dd>Force output in the PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force output in the PSF2 format (default).</dd> 
<dt><b>--codepage=page</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. See psfpages(1) for a list of valid codepage names.</dd>
</dl> <h2>SEE ALSO</h2>
<p>psf2wof(1), psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
