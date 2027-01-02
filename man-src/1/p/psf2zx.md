---
title: "psf2zx(1)"
name: "psf2zx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2zx/"
description: "psf2zx – convert a PSF font to Spectrum format"
---

<p>psf2zx – convert a PSF font to Spectrum format</p> <h2>SYNOPSIS</h2>
<pre><code>psf2zx [--tap] [--naked] [--rom=romfile] [--sna=snapfile] [--mode=bare] [--mode=merge1] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2zx converts a PSF font into a font suitable for use on a Sinclair Spectrum.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--p3dos</b></dt> 
<dd>Sets the output format to Spectrum +3DOS, with a 128-byte header followed by the font data. This is the default output format.</dd> 
<dt><b>--tap</b></dt> 
<dd>Sets the output format to .TAP (Spectrum emulator tape image). The resulting TAP image will contain a single file called T:font.bin.</dd> 
<dt><b>--naked</b></dt> 
<dd>Sets the output format to a simple 768-byte binary file will be written, with no header or trailer records.</dd> 
<dt><b>--rom=romfile</b></dt> 
<dd>Sets the output to be a Spectrum ROM, based on the ROM image in <i>romfile.</i> The file written will be a copy of <i>romfile</i> but with the font replaced by the result of psf2zx.</dd> 
<dt><b>--sna=snapfile</b></dt> 

</dl>
<p>Sets the output to be a .SNA snapshot, based on the snapshot passed as <i>snapfile.</i> The file written will be a copy of <i>snapfile</i> but with the font replaced by the result of psf2zx.</p>
<p>This depends on the CHARS system variable having been set up so that the game outputs using the ROM routines; if the program in the snapshot uses some other form of output, it may leave CHARS alone or set it to a random value. For example, the font in the game <i>2112</i> cannot be replaced using this method.</p>
<dl> 
<dt><b>--mode=raw</b></dt> 
<dd>Copies characters 32-127 from the PSF file, without attempting to translate the pound sign, up arrow or copyright symbol. This is the default conversion mode if the source file has no Unicode directory.</dd> 
<dt><b>--mode=merge1</b></dt> 
<dd>Copies characters from the PSF file, converting the pound sign, up arrow and copyright symbol. This is the default conversion if the source file has a Unicode directory. If this option is selected but the source file has no Unicode directory, it will be assumed to be using a variant of the ISO-8859-1 codepage with the up-arrow at character position 18h (based on LAT1-08.PSF supplied with Linux).</dd>
</dl> <h2>BUGS</h2>
<p>The behaviour of the 'merge1' mode is ugly when applied to non-Unicode PSF files.</p> <h2>SEE ALSO</h2>
<p>zx2psf(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
