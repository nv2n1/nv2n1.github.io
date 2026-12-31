---

title: "png2yuv(1)"
name: "png2yuv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-png2yuv/"
description: "png2yuv – Convert PNG images to the YUV4MPEG stream format."
---

<p>png2yuv – Convert PNG images to the YUV4MPEG stream format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>png2yuv [-b num] [-f num] [-I num] [-L num] [-n num] [-j filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>png2yuv</b> decompresses a sequence of PNG files and pipes the image data to stdout as a YUV4MPEG2 stream. Any 8bit/pixel PNG format supported by libpng can be read. stdout will be filled with the YUV4MPEG movie data stream, so be prepared to pipe it on to mpeg2enc or to write it into a file.</p>
<p><b>This tool is incomplete.</b> The alternative utility you are probably looking for is <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), which is also included in MJPEGtools.</p>
 <h2>OPTIONS</h2>
<p><b>png2yuv</b> accepts the following options:</p>

<dl> 
<dt><b>-b</b><i> num</i></dt> 
<dd>Frame offset: skip output of the first 'num' frames. (default: 0)</dd> 
<dt><b>-f</b><i> num</i></dt> 
<dd>Set the frame rate of stream accepts the same numbers. Not default, this option has to be specified.</dd> 
<dt><b>-I</b><i> num</i></dt> 
<dd>interlacing mode: p = none / progressive <br/> t = top field first <br/> b = bottom field first <br/> No default, this option has to be specified.</dd> 
<dt><b>-L</b><i> num</i></dt> 
<dd>0 = non-interleaved (two successive fields per PNG file) <br/> 1 = interleaved fields</dd> 
<dt><b>-S</b><i> samp_mode</i></dt> 
<dd>chroma subsampling mode, only for professionals, for more info see ppmtoy4m and the YUV guide on http://www.mir.com/DMG/. <br/> default: 420_jpeg</dd> 
<dt><b>-n</b><i> num</i></dt> 
<dd>Specifies the nummber of frames to process. (default: all = -1)</dd> 
<dt><b>-j</b><i> {1}%{2}d{3}</i></dt> 
<dd>Read PNG frames with the name components as follows: <br/> {1} PNG filename prefix (e g: picture_ ) <br/> {2} Counting placeholder (like in C, printf, eg 06 )) <br/> {3} File extension. Something like this: .png A correct description of the files could look like this: picture_%06d.png</dd> 
<dt><b>-v</b><i> num</i></dt> 
<dd>Verbosity level (0, 1 or 2)  </dd>
</dl> <h2>BUGS</h2>
<p>The frame rate description does not seem to be up to date. The NTSC integer ratios are not supported (use floating point instead). As workaround specify a PAL (25) or native FILM (24) and set the right frame rate in mpeg2enc with the -F option. Interlaced handling is not implemented yet.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Gernot Ziegler. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1), <b><a href="/docs/linux/man/1-yuvmedianfilter/">yuvmedianfilter</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1)</p>
