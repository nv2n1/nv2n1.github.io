---

title: "lav2yuv(1)"
name: "lav2yuv"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lav2yuv/"
description: "lav2yuv – Convert a MJPEG file to raw yuv"
---

<p>lav2yuv – Convert a MJPEG file to raw yuv</p>
 <h2>SYNOPSIS</h2>
<pre><code>lav2yuv [options] lavfile1 [lavfile2 ... lavfileN]</code></pre><h2>DESCRIPTION</h2>
<p><b>lav2yuv</b> converts an MJPEG video sequence described by a sequence of MJPEG video files and/or edit lists pointing to such files into the simple uncompressed planar 4:2:0 Y'CbCr format, as used by <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1) MPEG encoder and image processing filters like <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1) or <b>yuv2dfilter</b>(1) or <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1).</p>
<p>Output is to stdout so that by piping the output of lav2yuv into a suitable pipeline it is possible to process and then encode or play back video recorded in any of the mjpegtools MJPEG container formats: AVI, quicktime or edit lists describing editted versions of video held in such files.</p>
<p>Mixing different files with different video formats is currently not possible.</p>
<p>The <b>-S -T -D</b> options are used for scene detection which is used by linux video studio.</p>
 <h2>OPTIONS</h2>
<p><b>lav2yuv</b> accepts the following options:</p>

<dl> 
<dt><b>-m</b></dt> 
<dd>Force mono-chrome</dd> 
<dt><b>-c</b></dt> 
<dd>Conceal frames containing corrupt MJPEG data by repeating the preceeding good frame.</dd> 
<dt><b>-S</b><i> list.el</i></dt> 
<dd>Output a scene list with scene detection</dd> 
<dt><b>-T</b><i> num</i></dt> 
<dd>Set scene detection threshold to num (default: 4)</dd> 
<dt><b>-D</b><i> num</i></dt> 
<dd>Width decimation to use for scene detection (default: 2)</dd> 
<dt><b>-o</b><i> num</i></dt> 
<dd>Frame offset - skip <i>num</i> frames at the beginning. if <i>num</i> is negative all but the last <i>num</i> frames are skipped</dd> 
<dt><b>-f</b><i> num</i></dt> 
<dd>Only <i>num</i> frames are written to stdout. 0 means that all frames are processed.</dd> 
<dt><b>-A</b><i> width:height</i></dt> 
<dd>Set/override the sample aspect ratio (SAR) emitted in the output stream header. Currently, the SAR is only auto-detected for DV files, and guessed otherwise.</dd> 
<dt><b>-P</b><i> width:height</i></dt> 
<dd>Set the intended/approximate display aspect ratio (DAR) for the stream. This value is only used to guess the SAR when it cannot be detected from the input stream. The default DAR is '4:3' (corresponding to a standard TV screen); another useful value is '16:9' (corresponding to widescreen TV).</dd> 
<dt><b>-C</b><i> chroma</i></dt> 
<dd>Set output chroma (default: '420jpeg'). Currently, '420jpeg', '420mpeg2', '420paldv', '422' are available.</dd> 
<dt><b>-x</b></dt> 
<dd>Exchange fields. Useful if the field order was reversed during editing.</dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was originally written by Bernhard Praschinger. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1), <b><a href="/docs/linux/man/1-yuvplay/">yuvplay</a></b>(1)</p>
