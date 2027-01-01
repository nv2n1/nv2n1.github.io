---
title: "jxrdecapp(1)"
name: "jxrdecapp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jxrdecapp/"
description: "JxrDecApp – JPEG XR Decoder Utility"
---

<p>JxrDecApp – JPEG XR Decoder Utility</p> <h2>DESCRIPTION</h2>
<p>JPEG XR Decoder Utility Copyright 2013 Microsoft Corporation - All Rights Reserved</p>
<p>./debian/tmp/usr/bin/JxrDecApp [options]...</p>
<dl> 
<dt><b>-i</b> input.jxr/wdp</dt> 
<dd>Input JPEG XR/HD Photo file name</dd> 
<dt><b>-o</b> output.bmp/pnm/tif/jxr</dt> 
<dd>Output image file name bmp: &lt;=8bpc, BGR pnm: &gt;=8bpc, RGB tif: &gt;=8bpc, RGB jxr: for compressed domain transcode</dd> 
<dt><b>-c</b> format</dt> 
<dd>Specifies the uncompressed output format 0: 24bppBGR 1: 1bppBlackWhite 2: 8bppGray 3: 16bppGray 4: 16bppGrayFixedPoint 5: 16bppGrayHalf 7: 32bppGrayFixedPoint 8: 32bppGrayFloat 9: 24bppRGB</dd> 
<dt>10: 48bppRGB</dt> 
<dd>11: 48bppRGBFixedPoint 12: 48bppRGBHalf 14: 96bppRGBFixedPoint 15: 128bppRGBFloat 16: 32bppRGBE 17: 32bppCMYK 18: 64bppCMYK 22: 32bppBGRA 23: 64bppRGBA 24: 64bppRGBAFixedPoint 25: 64bppRGBAHalf 27: 128bppRGBAFixedPoint 28: 128bppRGBAFloat 29: 16bppBGR555 30: 16bppBGR565 31: 32bppBGR101010 32: 40bppCMYKA 33: 80bppCMYKA 34: 32bppBGR</dd> 
<dt><b>-r</b> top left height width</dt> 
<dd>Specifies the rectangle for region decode</dd> 
<dt><b>-T</b> m</dt> 
<dd>Reduced resolution (mipmap) decode 0: Full resolution (default) 1: 1/2 res (down-sampled from full res) 2: 1/4 res (native decode) 3: 1/8 res (down-sampled from 1/4 res) 4: 1/16 res (native decode)</dd>
<dd>&gt;4: 1/(2^m) res (down-sampled from 1/16 res)</dd></dl>
<dl> 
<dt><b>-O</b> orientation</dt> 
<dd>0: No transformation (default) 1: Flip vertically 2: Flip horizontally 3: Flip vertically &amp; horizontally 4: Rotate 90 degrees CW 5: Rotate 90 degrees CW &amp; flip vertically 6: Rotate 90 degrees CW &amp; flip horizontally 7: Rotate 90 degrees CW &amp; flip vert &amp; horiz</dd> 
<dt><b>-s</b> skip subbands</dt> 
<dd>Used for compressed domain transcoding 0: All subbands included (default) 1: Skip flexbits 2: Skip highpass 3: Skip highpass &amp; lowpass (DC only)</dd> 
<dt><b>-a</b> alpha decode</dt> 
<dd>0: Decode without alpha channel 1: Decode only alpha channel 2: Decode image &amp; alpha (default)</dd> 
<dt><b>-p</b> strength</dt> 
<dd>Post processing filter strength 0: None (default) 1: Light 2: Medium 3: Strong 4: Very strong</dd> 
<dt><b>-C</b></dt> 
<dd>Suppress overlapping boundary macro blocks (Used for compressed domain tile extraction)</dd> 
<dt><b>-t</b></dt> 
<dd>Display timing information</dd> 
<dt><b>-v</b></dt> 
<dd>Display verbose decoder information</dd>
</dl>
<p>Eg: ./debian/tmp/usr/bin/JxrDecApp <b>-i</b> input.jxr <b>-o</b> output.bmp <b>-c</b> 0</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
