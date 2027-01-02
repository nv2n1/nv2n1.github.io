---
title: "mda2psf(1)"
name: "mda2psf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mda2psf/"
description: "mda2psf – extract the font from a dump of the IBM PC MDA ROM"
---

<p>mda2psf – extract the font from a dump of the IBM PC MDA ROM</p> <h2>SYNOPSIS</h2>
<pre><code>mda2psf [--codepage=page] [--compaq] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>mda2psf converts the 14-pixel font in the character ROM used by IBM's MDA and CGA video cards to PC Screen Font format. <a href="/docs/linux/man/1-raw2psf/">raw2psf</a>(1) can handle most ROM dumps (including the two 8-pixel fonts in this ROM), but the 14-pixel font requires a specialised utility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=page</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. The original MDA ROM used codepage 437. See psfpages(1) for a list of valid codepage names.</dd> 
<dt><b>--compaq</b></dt> 
<dd>Assume the input file is in the format used by the Compaq CGA ROM, not the IBM MDA/CGA ROM.</dd>
</dl> <h2>SEE ALSO</h2>
<p>psfs2mda(1), <a href="/docs/linux/man/1-raw2psf/">raw2psf</a>(1), psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
