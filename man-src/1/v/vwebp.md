---
title: "vwebp(1)"
name: "vwebp"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vwebp/"
description: "vwebp – decompress a WebP file and display it in a window"
---

<p>vwebp – decompress a WebP file and display it in a window</p> <h2>SYNOPSIS</h2>
<pre><code>vwebp [options] input_file.webp</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>vwebp</b> command.</p>
<p><b>vwebp</b> decompresses a WebP file and displays it in a window using OpenGL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage summary.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-noicc</b></dt> 
<dd>Don't use the ICC profile if present.</dd> 
<dt><b>-nofancy</b></dt> 
<dd>Don't use the fancy YUV420 upscaler.</dd> 
<dt><b>-nofilter</b></dt> 
<dd>Disable in-loop filtering.</dd> 
<dt><b>-dither</b><i> strength</i></dt> 
<dd>Specify a dithering <b>strength</b> between 0 and 100. Dithering is a post-processing effect applied to chroma components in lossy compression. It helps by smoothing gradients and avoiding banding artifacts. Default: 50.</dd> 
<dt><b>-noalphadither</b></dt> 
<dd>By default, quantized transparency planes are dithered during decompression, to smooth the gradients. This flag will prevent this dithering.</dd> 
<dt><b>-usebgcolor</b></dt> 
<dd>Fill transparent areas with the bitstream's own background color instead of checkerboard only. Default is white for non-animated images.</dd> 
<dt><b>-mt</b></dt> 
<dd>Use multi-threading for decoding, if possible.</dd> 
<dt><b>-info</b></dt> 
<dd>Display image information on top of the decoded image.</dd> 
<dt><b>--</b><i> string</i></dt> 
<dd>Explicitly specify the input file. This option is useful if the input file starts with an '-' for instance. This option must appear <b>last</b>. Any other options afterward will be ignored. If the input file is &quot;-&quot;, the data will be read from <i>stdin</i> instead of a file.</dd>
</dl> <h2>KEYBOARD SHORTCUTS</h2>
<dl> 
<dt><b>'c'</b></dt> 
<dd>Toggle use of color profile.</dd> 
<dt><b>'b'</b></dt> 
<dd>Toggle display of background color.</dd> 
<dt><b>'i'</b></dt> 
<dd>Overlay file information.</dd> 
<dt><b>'d'</b></dt> 
<dd>Disable blending and disposal process, for debugging purposes.</dd> 
<dt><b>'q' / 'Q' / ESC</b></dt> 
<dd>Quit.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>vwebp</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>vwebp</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLES</h2>
<p>vwebp picture.webp <br/> vwebp picture.webp -mt -dither 0 <br/> vwebp -- ---picture.webp</p>
 <h2>AUTHORS</h2>
<p><b>vwebp</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dwebp/">dwebp</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p>
