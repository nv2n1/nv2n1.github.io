---
title: "zx2psf(1)"
name: "zx2psf"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zx2psf/"
description: "zx2psf – convert a Spectrum font to PSF format"
---

<p>zx2psf – convert a Spectrum font to PSF format</p> <h2>SYNOPSIS</h2>
<pre><code>zx2psf [--rom] [--sna] [--mode=bare] [--mode=merge1] [--mode=latin1] [--mode=synth1] [--mode=move1] [--graphics=none] [--graphics=block] [--graphics=udg] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>zx2psf converts a Spectrum font (either a +3DOS file, a TAP file with one member, or a raw memory dump) to PSF format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--rom</b></dt> 
<dd>The file is a Spectrum ROM image; extract the embedded font.</dd> 
<dt><b>--sna</b></dt> 
<dd>The file is a Spectrum SNA snapshot image; if it contains a font, extract it. This depends on the CHARS system variable having been set up so that the game outputs using the ROM routines; if the program in the snapshot uses some other form of output, it may leave CHARS alone or set it to a random value. For example, the font in the game <i>2112</i> cannot be found using this method.</dd> 
<dt><b>--mode=bare</b></dt> 
<dd>The Spectrum font is copied as-is. Characters outside the range defined by the Spectrum are set to blank.</dd> 
<dt><b>--mode=latin1</b></dt> 
<dd>The Spectrum font is copied as-is. Characters outside the range defined by the Spectrum are set to those in LAT1-01.PSF (which is based on ISO-8859-1, but with extra character shapes).</dd> 
<dt><b>--mode=merge1</b></dt> 
<dd>As latin1 above, but the pound sign, up arrow and copyright characters are moved to their correct positions for ISO Latin-1.</dd> 
<dt><b>--mode=synth1</b></dt> 
<dd>As merge1, except that the Latin-1 characters are mostly generated from the Spectrum characters rather than being copied from LAT1-08.PSF. If this option is used the font will require manual editing afterwards to make it look better.</dd> 
<dt><b>--mode=move1</b></dt> 
<dd>As bare, but the pound sign and copyright characters are moved to their correct positions for ISO Latin-1.</dd> 
<dt><b>--graphics=none</b></dt> 
<dd>The graphics characters 128-159 will be blank (--mode=bare) or those from LAT1-08.PSF (other modes).</dd> 
<dt><b>--graphics=block</b></dt> 
<dd>Characters 128-143 will be the Spectrum block graphics. 144-159 will be blank (--mode=bare) or those from LAT1-08.PSF (other modes).</dd> 
<dt><b>--graphics=udg</b></dt> 
<dd>Characters 128-143 will be the Spectrum block graphics. If the --sna option was present, characters 144-159 will be the first 16 user-defined graphics; otherwise they will be copies of &quot;A&quot; to &quot;P&quot;. If --mode=bare is set, characters 160-164 will be the last five UDGs (if the --sna option is present) or copies of &quot;Q&quot; to &quot;U&quot; (otherwise).</dd> 
<dt><b>--psf1 Output in the PSF1 format.</b></dt> 
 
<dt><b>--psf2 Output in the PSF2 format (default).</b></dt> 

</dl> <h2>BUGS</h2>
<p>The whole Latin-1 thing is ugly. Fortunately zx2psf always puts a correct Unicode directory on the resulting file, so Unicode-aware utilities should always be able to find the correct character.</p> <h2>SEE ALSO</h2>
<p>psf2zx(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
