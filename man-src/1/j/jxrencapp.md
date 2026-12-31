---
title: "jxrencapp(1)"
name: "jxrencapp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jxrencapp/"
description: "JxrEncApp – JPEG XR Encoder Utility"
---

<p>JxrEncApp – JPEG XR Encoder Utility</p> <h2>DESCRIPTION</h2>
<p>JPEG XR Encoder Utility Copyright 2013 Microsoft Corporation - All Rights Reserved</p>
<p>./debian/tmp/usr/bin/JxrEncApp [options]...</p>
<dl> 
<dt><b>-i</b> input.bmp/pnm/tif/hdr</dt> 
<dd>Input image file name bmp: &lt;=8bpc, BGR pnm: &gt;=8bpc, RGB tif: &gt;=8bpc, RGB hdr: 32bppRGBE only</dd> 
<dt><b>-o</b> output.jxr</dt> 
<dd>Output JPEG XR file name</dd> 
<dt><b>-q</b> quality</dt> 
<dd>[0.0 - 1.0) Default = 1.0, lossless</dd> 
<dt>or quantization</dt> 
<dd>[1 - 255] Default = 1, lossless</dd> 
<dt><b>-c</b> format</dt> 
<dd>Required to define uncompressed source pixel format 0: 24bppBGR 1: 1bppBlackWhite 2: 8bppGray 3: 16bppGray 4: 16bppGrayFixedPoint 5: 16bppGrayHalf 7: 32bppGrayFixedPoint 8: 32bppGrayFloat 9: 24bppRGB</dd> 
<dt>10: 48bppRGB</dt> 
<dd>11: 48bppRGBFixedPoint 12: 48bppRGBHalf 14: 96bppRGBFixedPoint 15: 128bppRGBFloat 16: 32bppRGBE 17: 32bppCMYK 18: 64bppCMYK 22: 32bppBGRA 23: 64bppRGBA 24: 64bppRGBAFixedPoint 25: 64bppRGBAHalf 27: 128bppRGBAFixedPoint 28: 128bppRGBAFloat 29: 16bppBGR555 30: 16bppBGR565 31: 32bppBGR101010 32: 40bppCMYKA 33: 80bppCMYKA 34: 32bppBGR</dd> 
<dt><b>-d</b> chroma sub-sampling</dt> 
<dd>0: Y-only 1: YCoCg 4:2:0 2: YCoCg 4:2:2 3: YCoCg 4:4:4 (default)</dd>
<dd>(if not set is 4:4:4 for quality &gt;= 0.5 or 4:2:0 for quality &lt; 0.5)</dd></dl>
<dl> 
<dt><b>-l</b> overlapping</dt> 
<dd>0: No overlapping 1: One level overlapping (default) 2: Two level overlapping</dd>
<dd>(if not set is One for quality &gt;= 0.5 or Two for quality &lt; 0.5)</dd></dl>
<dl> 
<dt><b>-f</b></dt> 
<dd>Turn off frequency order bit stream (to spatial)</dd> 
<dt><b>-p</b></dt> 
<dd>Turn off progressive mode (to sequential)</dd> 
<dt><b>-t</b></dt> 
<dd>Display timing information</dd> 
<dt><b>-v</b></dt> 
<dd>Display verbose encoder information</dd> 
<dt><b>-V</b> tile_wd0 [tile_wd1 ... ]</dt> 
<dd>Macro block columns per tile</dd> 
<dt><b>-H</b> tile_ht0 [tile_ht1 ... ]</dt> 
<dd>Macro block rows per tile</dd> 
<dt><b>-U</b> num_v_tiles num_h_tiles</dt> 
<dd>Vertical &amp; horizontal tile count for uniform tiling</dd> 
<dt><b>-b</b> Black/White</dt> 
<dd>Applies to 1bpp black/white images 0: 0 = black (default) 1: 0 = white</dd> 
<dt><b>-a</b> alpha channel format</dt> 
<dd>Required for any pixel format with an alpha channel 2: Planar alpha (default) 3: Interleaved alpha Other: Reserved, do not use</dd> 
<dt><b>-Q</b> quantization for alpha</dt> 
<dd>[1 - 255] Default = 1, lossless</dd> 
<dt><b>-F</b> trimmed flexbits</dt> 
<dd>[0 - 15] 0: no trimming (default) 15: trim all</dd> 
<dt><b>-s</b> skip subbands</dt> 
<dd>0: All subbands included (default) 1: Skip flexbits 2: Skip highpass 3: Skip highpass &amp; lowpass (DC only)</dd>
</dl>
<p>Eg: ./debian/tmp/usr/bin/JxrEncApp <b>-i</b> input.bmp <b>-o</b> output.jxr <b>-q</b> 0.9</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
