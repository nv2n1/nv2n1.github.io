---
title: "img2webp(1)"
name: "img2webp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-img2webp/"
description: "img2webp – create animated WebP file from a sequence of input images."
---

<p>img2webp – create animated WebP file from a sequence of input images.</p> <h2>SYNOPSIS</h2>
<pre><code>img2webp [file_options] [[frame_options] frame_file]... [-o webp_file]
img2webp argument_file_name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>img2webp</b> command.</p>
<p><b>img2webp</b> compresses a sequence of images using the animated WebP format. Input images can either be PNG, JPEG, TIFF or WebP. If a single file name (not starting with the character '-') is supplied as the argument, the command line arguments are actually tokenized from this file. This allows for easy scripting or using a large number of arguments.</p> <h2>FILE-LEVEL OPTIONS</h2>
<p>The file-level options are applied at the beginning of the compression process, before the input frames are read.</p>
<dl> 
<dt><b>-o</b><i> string</i></dt> 
<dd>Specify the name of the output WebP file.</dd> 
<dt><b>-min_size</b></dt> 
<dd>Encode images to achieve smallest size. This disables key frame insertion and picks the parameters resulting in the smallest output for each frame. It uses lossless compression by default, but can be combined with -q, -m, -lossy or -mixed options.</dd> 
<dt><b>-kmin</b><i> int</i></dt> 
 
<dt><b>-kmax</b><i> int</i></dt> 
<dd>Specify the minimum and maximum distance between consecutive key frames (independently decodable frames) in the output animation. The tool will insert some key frames into the output animation as needed so that this criteria is satisfied. <br/> <b>-mixed</b> Mixed compression mode: optimize compression of the image by picking either lossy or lossless compression for each frame heuristically. This global option disables the local option <b>-lossy</b> and <b>-lossless</b> .</dd> 
<dt><b>-near_lossless</b><i> int</i></dt> 
<dd>Specify the level of near-lossless image preprocessing. This option adjusts pixel values to help compressibility, but has minimal impact on the visual quality. It triggers lossless compression mode automatically. The range is 0 (maximum preprocessing) to 100 (no preprocessing, the default). The typical value is around 60. Note that lossy with <b>-q 100</b> can at times yield better results.</dd> 
<dt><b>-sharp_yuv</b></dt> 
<dd>Use more accurate and sharper RGB-&gt;YUV conversion. Note that this process is slower than the default 'fast' RGB-&gt;YUV conversion.</dd> 
<dt><b>-loop</b><i> int</i></dt> 
<dd>Specifies the number of times the animation should loop. Using '0' means 'loop indefinitely'.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>-h, -help</b></dt> 
<dd>A short usage summary.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the version numbers of the relevant libraries used.  </dd>
</dl> <h2>PER-FRAME OPTIONS</h2>
<p>The per-frame options are applied for the images following as arguments in the command line. They can be modified any number of times preceding each particular input image.</p>
<dl> 
<dt><b>-d</b><i> int</i></dt> 
<dd>Specify the image duration in milliseconds.</dd> 
<dt><b>-lossless, -lossy</b></dt> 
<dd>Compress the next image(s) using lossless or lossy compression mode. The default mode is lossless.</dd> 
<dt><b>-q</b><i> float</i></dt> 
<dd>Specify the compression factor between 0 and 100. The default is 75.</dd> 
<dt><b>-m</b><i> int</i></dt> 
<dd>Specify the compression method to use. This parameter controls the trade off between encoding speed and the compressed file size and quality. Possible values range from 0 to 6. Default value is 4. When higher values are used, the encoder will spend more time inspecting additional encoding possibilities and decide on the quality gain. Lower value can result in faster processing time at the expense of larger file size and lower compression quality.</dd> 
<dt><b>-exact, -noexact</b></dt> 
<dd>Preserve or alter RGB values in transparent area. The default is <b>-noexact</b>, to help compressibility. Note <b>-noexact</b> may cause artifacts in frames compressed with <b>-lossy</b>.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>img2webp</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>img2webp</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLE</h2>
<p>img2webp -loop 2 in0.png -lossy in1.jpg -d 80 in2.tiff -o out.webp</p>
 <h2>AUTHORS</h2>
<p><b>img2webp</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written by Pascal Massimino &lt;pascal.massimino@gmail.com&gt;, for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-webpmux/">webpmux</a></b>(1), <b><a href="/docs/linux/man/1-gif2webp/">gif2webp</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p>
