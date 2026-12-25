---

title: "ffmpeg-scaler(1)"
name: "ffmpeg-scaler"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-scaler/"
description: "ffmpeg-scaler – FFmpeg video scaling and pixel format converter"
---

<p>ffmpeg-scaler – FFmpeg video scaling and pixel format converter</p> <h2>DESCRIPTION</h2>
<p>The FFmpeg rescaler provides a high-level interface to the libswscale library image conversion utilities. In particular it allows one to perform image rescaling and pixel format conversion.</p> <h2>SCALER OPTIONS</h2>
<p>The video scaler supports the following named options.</p>
<p>Options may be set by specifying -<i>option</i> <i>value</i> in the FFmpeg tools, with a few API-only exceptions noted below. For programmatic use, they can be set explicitly in the &quot;SwsContext&quot; options or through the <i>libavutil/opt.h</i> API.</p>
<dl> 
<dt><b>sws_flags</b></dt> 
<dd>Set the scaler flags. This is also used to set the scaling algorithm. Only a single algorithm should be selected. Default value is <b>bicubic</b>. <p>It accepts the following values:</p> </dd>
</dl> <dl> 
<dt><b>fast_bilinear</b></dt> 
<dd>Select fast bilinear scaling algorithm.</dd> 
<dt><b>bilinear</b></dt> 
<dd>Select bilinear scaling algorithm.</dd> 
<dt><b>bicubic</b></dt> 
<dd>Select bicubic scaling algorithm.</dd> 
<dt><b>experimental</b></dt> 
<dd>Select experimental scaling algorithm.</dd> 
<dt><b>neighbor</b></dt> 
<dd>Select nearest neighbor rescaling algorithm.</dd> 
<dt><b>area</b></dt> 
<dd>Select averaging area rescaling algorithm.</dd> 
<dt><b>bicublin</b></dt> 
<dd>Select bicubic scaling algorithm for the luma component, bilinear for chroma components.</dd> 
<dt><b>gauss</b></dt> 
<dd>Select Gaussian rescaling algorithm.</dd> 
<dt><b>sinc</b></dt> 
<dd>Select sinc rescaling algorithm.</dd> 
<dt><b>lanczos</b></dt> 
<dd>Select Lanczos rescaling algorithm. The default width (alpha) is 3 and can be changed by setting &quot;param0&quot;.</dd> 
<dt><b>spline</b></dt> 
<dd>Select natural bicubic spline rescaling algorithm.</dd> 
<dt><b>print_info</b></dt> 
<dd>Enable printing/debug logging.</dd> 
<dt><b>accurate_rnd</b></dt> 
<dd>Enable accurate rounding.</dd> 
<dt><b>full_chroma_int</b></dt> 
<dd>Enable full chroma interpolation.</dd> 
<dt><b>full_chroma_inp</b></dt> 
<dd>Select full chroma input.</dd> 
<dt><b>bitexact</b></dt> 
<dd>Enable bitexact output.</dd> 
<dt><b>unstable</b></dt> 
<dd>Allow the use of experimental new code. May subtly affect the output or even produce wrong results. For testing only.</dd>
</dl> 
<dl> 
<dt><b>srcw</b> <i>(API only)</i></dt> 
<dd>Set source width.</dd> 
<dt><b>srch</b> <i>(API only)</i></dt> 
<dd>Set source height.</dd> 
<dt><b>dstw</b> <i>(API only)</i></dt> 
<dd>Set destination width.</dd> 
<dt><b>dsth</b> <i>(API only)</i></dt> 
<dd>Set destination height.</dd> 
<dt><b>src_format</b> <i>(API only)</i></dt> 
<dd>Set source pixel format (must be expressed as an integer).</dd> 
<dt><b>dst_format</b> <i>(API only)</i></dt> 
<dd>Set destination pixel format (must be expressed as an integer).</dd> 
<dt><b>src_range</b> <i>(boolean)</i></dt> 
<dd>If value is set to 1, indicates source is full range. Default value is 0, which indicates source is limited range.</dd> 
<dt><b>dst_range</b> <i>(boolean)</i></dt> 
<dd>If value is set to 1, enable full range for destination. Default value is 0, which enables limited range.</dd> 
<dt><b>gamma</b> <i>(boolean)</i></dt> 
<dd>If value is set to 1, enable gamma correct scaling. Default value is 0.</dd> 
<dt><b>param0, param1</b></dt> 
<dd>Set scaling algorithm parameters. The specified values are specific of some scaling algorithms and ignored by others. The specified values are floating point number values.</dd> 
<dt><b>sws_dither</b></dt> 
<dd>Set the dithering algorithm. Accepts one of the following values. Default value is <b>auto</b>.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>automatic choice</dd> 
<dt><b>none</b></dt> 
<dd>no dithering</dd> 
<dt><b>bayer</b></dt> 
<dd>bayer dither</dd> 
<dt><b>ed</b></dt> 
<dd>error diffusion dither</dd> 
<dt><b>a_dither</b></dt> 
<dd>arithmetic dither, based using addition</dd> 
<dt><b>x_dither</b></dt> 
<dd>arithmetic dither, based using xor (more random/less apparent patterning that a_dither).</dd>
</dl> 
<dl> 
<dt><b>alphablend</b></dt> 
<dd>Set the alpha blending to use when the input has alpha but the output does not. Default value is <b>none</b>.</dd>
</dl> <dl> 
<dt><b>uniform_color</b></dt> 
<dd>Blend onto a uniform background color</dd> 
<dt><b>checkerboard</b></dt> 
<dd>Blend onto a checkerboard</dd> 
<dt><b>none</b></dt> 
<dd>No blending</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libswscale/">libswscale</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
