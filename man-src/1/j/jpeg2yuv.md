---

title: "jpeg2yuv(1)"
name: "jpeg2yuv"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpeg2yuv/"
description: "jpeg2yuv – Convert jpeg images to the yuv format."
---

<p>jpeg2yuv – Convert jpeg images to the yuv format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>jpeg2yuv [-b num] [-f num] [-I num] [-A ratio] [-L num] [-n num] [-l num] [-j filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>jpeg2yuv</b> decompresses a sequence of JPEG files and pipes the image data to stdout as a YUV4MPEG2 stream. Any JPEG format supported by libjpeg can be read. stdout will be filled with the YUV4MPEG2 movie data stream, so be prepared to pipe it on to mpeg2enc or to write it into a file.</p>
 <h2>OPTIONS</h2>
<p><b>jpeg2yuv</b> accepts the following options:</p>

<dl> 
<dt><b>-b</b><i> num</i></dt> 
<dd>Frame offset: skip output of the first 'num' frames. (default: 0)</dd> 
<dt><b>-f</b><i> num</i></dt> 
<dd>Set the frame rate of stream accepts the same numbers. No default, this option has to be specified.</dd> 
<dt><b>-A</b><i> ratio</i></dt> 
<dd>Sample aspect ratio. Default is square pixels (1:1)</dd> 
<dt><b>-I</b><i> num</i></dt> 
<dd>interlacing mode: p = none / progressive <br/> t = top field first <br/> b = bottom field first <br/> No default, this option has to be specified.</dd> 
<dt><b>-L</b><i> num</i></dt> 
<dd>0 = non-interlaced (two successive fields per JPEG file) <br/> 1 = interlaced fields</dd> 
<dt><b>-l</b><i> num</i></dt> 
<dd>Specifies the number of loops (default: 0 loops ) <br/> When this option is not used the given range of images is only processed once. If you use this option with num of -1 jpeg2yuv will loop forever writing the image to stdout. When you use n &gt; 0 it will loop n-times till it finishes.</dd> 
<dt><b>-n</b><i> num</i></dt> 
<dd>Specifies the number of frames to process. (default: all = -1)</dd> 
<dt><b>-j</b><i> {1}%{2}d{3}</i></dt> 
<dd>Read JPEG frames with the name components as follows: <br/> {1} JPEG filename prefix (e g: picture_ ) <br/> {2} Counting placeholder (like in C, printf, eg 06 )) <br/> {3} File extension. Something like this: .jpg A correct description of the files could look like this: picture_%06d.jpg <p>If this option is omited, the filenames are read from stdin. For example: <br/> $ls *jpg | jpeg2yuv -f 25 -I p &gt; result.yuv</p> </dd> 
<dt><b>-R</b><i> 1 or 0</i></dt> 
<dd>rescale YUV color values from 0-255 to 16-235 (default: 1)</dd> 
<dt><b>-v</b><i> num</i></dt> 
<dd>Verbosity level (0, 1 or 2)  </dd>
</dl> <h2>BUGS</h2>
<p>The frame rate description seems not to be up to date. The NTSC integer ratios seem not to be supported. As a workaround specify a PAL (25) or FILM (24) and set the right frame rate in mpeg2enc with the -F option.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Bernhard Praschinger. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1), <b><a href="/docs/linux/man/1-yuvmedianfilter/">yuvmedianfilter</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1)</p>
