---
title: "psfs2cpi(1)"
name: "psfs2cpi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psfs2cpi/"
description: "psfs2cpi – Construct a .CPI codepage from one or more PSF files"
---

<p>psfs2cpi – Construct a .CPI codepage from one or more PSF files</p> <h2>SYNOPSIS</h2>
<pre><code>psfs2cpi [--device=DEV] [--comment=TEXT] [--drfont] [--nt] [ +CODEPAGE | +CODEPAGE=CPNAME ] INPUTFILE [INPUTFILE ...] [+CODEPAGE INPUTFILE [INPUTFILE ...]] OUTPUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>psfs2cpi combines one or more PSF files into a CPI file.</p>
<p>When run, it takes a list of codepage numbers. Each number should then be followed by the names of one or more PSF files, from which the character shapes should be obtained. For example, the command:</p>
<p>psfs2cpi +437 eg8.psf eg16.psf +850 eg8.psf eg16.psf +860 eg8.psf eg16.psf +863 eh8.psf eh16.psf eg.cpi</p>
<p>will generate a CPI file called eg.cpi, containing codepages 437, 850, 860 and 863 in two sizes. The first three codepages will have been based on eg8.psf and eg16.psf; the last on eh8.psf and eh16.psf.</p>
<p>A codepage number can be followed by a directive saying which mapping table will actually be used. For example, if the start of the above command had read:</p>
<p>psfs2cpi +437=PPC437 ...</p>
<p>then codepage 437 would have been generated using the slightly different PPC437 mapping.</p>
<p>If the PSF files in question have Unicode directories, and the codepage is one of the ones known to psfs2cpi, then the appropriate glyphs will be extracted from the file; this is how three code pages can be based on a single PSF file. If the codepage number is not known, or the PSF file has no Unicode directory, then the first 256 characters of the PSF file will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--device=devname</b></dt> 
<dd>Sets the device name to store in the codepage file. This defaults to &quot;EGA&quot;; if you are generating a codepage file for the IBM Convertible, it should be set to &quot;LCD&quot;.</dd> 
<dt><b>--comment=comment</b></dt> 
<dd>Sets a comment which will be added to the end of the CPI file, such as a copyright message.</dd> 
<dt><b>--drfont</b></dt> 
<dd>Outputs in the compressed format used by DRDOS.</dd> 
<dt><b>--nt</b></dt> 
<dd>Outputs in the FONT.NT format used by Windows NT.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cpi2psf(1), cpicomp(1), cpidcomp(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
