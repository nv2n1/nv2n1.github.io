---
title: "avifdec(1)"
name: "avifdec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avifdec/"
description: "avifdec – decompress an AVIF file to an image file"
---

<p>avifdec – decompress an AVIF file to an image file</p> <h2>SYNOPSIS</h2>
<p>avifdec [options] input.avif output.[jpg|jpeg|png|y4m]</p><p>avifdec --info input.avif</p><h2>DESCRIPTION</h2>
<p><b>avifdec</b> decompresses an AVIF file to an image file. Output format can be either JPEG, PNG or YUV4MPEG2 (Y4M).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show syntax help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number.</dd> 
<dt><b>-j</b>, <b>--jobs</b> <i>J</i></dt> 
<dd>Number of jobs (worker threads), or `all' to potentially use as many cores as possible. (Default: all).</dd> 
<dt><b>-c</b>, <b>--codec</b> <i>C</i></dt> 
<dd>Codec to use.</dd>
</dl>
<p>Possible values depend on the codecs enabled at build time (see <b>--help</b> or <b>--version</b> for the available codecs). Default is auto-selected from the available codecs.</p><dl> 
<dt>Possible values are:</dt> 

</dl>
<ul> <li><b>aom</b></li> <li><b>dav1d</b></li> <li><b>libgav1</b></li>
</ul> <dl> 
<dt><b>-d</b>, <b>--depth</b> <i>D</i></dt> 
<dd>Output depth, either 8 or 16. (PNG only; For y4m, depth is retained, and JPEG is always 8bpc).</dd> 
<dt><b>-q</b>, <b>--quality</b> <i>Q</i></dt> 
<dd>Output quality in 0..100. (JPEG only, default: 90).</dd> 
<dt><b>--png-compress</b> <i>L</i></dt> 
<dd>PNG compression level in 0..9 (PNG only; 0=none, 9=max). Defaults to libpng’s builtin default.</dd> 
<dt><b>-u</b>, <b>--upsampling</b> <i>U</i></dt> 
<dd>Chroma upsampling (for 420/422). One of `automatic' (default), `fastest', `best', `nearest', or `bilinear'.</dd> 
<dt><b>-r</b>, <b>--raw-color</b></dt> 
<dd>Output raw RGB values instead of multiplying by alpha when saving to opaque formats (JPEG only; not applicable to y4m).</dd> 
<dt><b>--index</b> <i>I</i></dt> 
<dd>When decoding an image sequence or progressive image, specify which frame index to decode, where the first frame has index 0, or `all' to decode all frames. (Default: 0)</dd> 
<dt><b>--progressive</b></dt> 
<dd>Enable progressive AVIF processing. If a progressive image is encountered and --progressive is passed, avifdec will use --index to choose which layer to decode (in progressive order).</dd> 
<dt><b>--no-strict</b></dt> 
<dd>Disable strict decoding, which disables strict validation checks and errors.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Decode all frames and display all image information instead of saving to disk.</dd> 
<dt><b>--icc</b> <i>FILENAME</i></dt> 
<dd>Provide an ICC profile payload (implies --ignore-icc).</dd> 
<dt><b>--ignore-icc</b></dt> 
<dd>If the input file contains an embedded ICC profile, ignore it (no-op if absent).</dd> 
<dt><b>--size-limit</b> <i>C</i></dt> 
<dd>Maximum image size (in total pixels) that should be tolerated. (Default: 268435456).</dd> 
<dt><b>--dimension-limit</b> <i>C</i></dt> 
<dd>Maximum image dimension (width or height) that should be tolerated. Set to 0 to ignore. (Default: 32768).</dd> 
<dt><b>--</b></dt> 
<dd>Signal the end of options. Everything after this is interpreted as file names.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Decompress an AVIF file to a PNG file:</dt> 
<dd>$ <b>avifdec input.avif output.png</b></dd>
</dl> <h2>REPORTING BUGS</h2>
<dl> 
<dt>Bugs can be reported on GitHub at:</dt> 
<dd><a href="https://github.com/AOMediaCodec/libavif/issues">https://github.com/AOMediaCodec/libavif/issues</a></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>avifenc</b>(1)</p>
