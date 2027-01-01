---
title: "TIFFcodec(3)"
name: "tiffcodec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffcodec/"
description: "TIFFcodec – codec-related utility routines"
---

<p>TIFFcodec – codec-related utility routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>const TIFFCodec *TIFFFindCODEC(uint16_t scheme)</b></dt> 

</dl><dl> 
<dt><b>TIFFCodec *TIFFRegisterCODEC(uint16_t scheme, const char *method, TIFFInitMethod init)</b></dt> 

</dl><dl> 
<dt><b>void TIFFUnRegisterCODEC(TIFFCodec *codec)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsCODECConfigured(uint16_t scheme)</b></dt> 

</dl><dl> 
<dt><b>TIFFCodec *TIFFGetConfiguredCODECs(uint16_t scheme)</b></dt> 

</dl><dl> 
<dt><b>int TIFFSetCompressionScheme(TIFF *tif, int scheme)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>libtiff</b> supports a variety of compression schemes implemented by software <i>codecs</i>. Each codec adheres to a modular interface that provides for the decoding and encoding of image data; as well as some other methods for initialization, setup, cleanup, and the control of default strip and tile sizes. Codecs are identified by the associated value of the TIFF <b>Compression</b> tag; e.g. 5 for LZW compression.</p>
<p><b>TIFFFindCODEC()</b> ??????</p>
<p><b>TIFFUnRegisterCODEC()</b> ?????</p>
<p>The <b>TIFFRegisterCODEC()</b> routine can be used to augment or override the set of codecs available to an application. If the specified <i>scheme</i> already has a registered codec then it is <i>overridden</i> and any images with data encoded with this compression scheme will be decoded using the supplied codec.</p>
<p><b>TIFFIsCODECConfigured()</b> returns 1 if the codec is configured and working. Otherwise 0 will be returned.</p>
<p><b>TIFFGetConfiguredCODECs()</b> gets list of configured codecs, both built-in and registered by user. Function returns array of <b>TIFFCodec</b> records (the last record should be NULL) or NULL if function failed. Caller is responsible to free this structure.</p>
<p><b>TIFFSetCompressionScheme()</b> ????</p> <h2>DIAGNOSTICS</h2>
<p><b>No space to register compression scheme %s</b>:</p> <p><b>TIFFRegisterCODEC()</b> was unable to allocate memory for the data structures needed to register a codec.</p><p><b>Cannot remove compression scheme %s; not registered</b>:</p> <p><b>TIFFUnRegisterCODEC()</b> did not locate the specified codec in the table of registered compression schemes.</p><h2>SEE ALSO</h2>
<p>libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
