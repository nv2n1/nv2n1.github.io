---

title: "yuv2lav(1)"
name: "yuv2lav"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuv2lav/"
description: "yuv2lav – encodes lavtool's raw YUV frame streams into MJPEG files"
---

<p>yuv2lav – encodes lavtool's raw YUV frame streams into MJPEG files</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuv2lav [-f a|A|q|m] [-q num] [-b num] [-I num] [-m num] [-v num] [-w file] -o output-file</code></pre><h2>DESCRIPTION</h2>
<p>yuv2lav is a simple MJPEG encoder for raw YUV frame streams as they are emitted by <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1) or <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), for example. It reads its input from stdin and is capable of writing AVI and Quicktime.</p>
 <h2>OPTIONS</h2>
<p>The command line options allow to specify the output file name, JPEG encoding quality and the amount of memory that will be allocated for JPEG compressed data.</p>

<dl> 
<dt><b>-o</b><i> output-file</i></dt> 
<dd>This (compulsorary) option sets the name of the file that yuv2lav will write its output to. If the output file contains a % (e.g. file%02d.avi), the output will be written to multiple files in case this is necessary (file00.avi, file01.avi and so on).  </dd> 
<dt><b>-f</b><b> a</b>|<b>A</b>|<b>q</b></dt> 
<dd>This sets the output file format, which has to be one of <br/> <b> a</b> - for AVI file output, <br/> <b> A</b> - for AVI with reversed fields, <br/> <b> q</b> - for Quicktime output or <br/> AVI with reversed field of course only makes sense if yuv2lav's feed is an interlaced video source and should only be needed if you experience frame reversal problems in your output. If you don't use that option yuv2lav will set the output format to AVI if the last 3 char are avi, or to Quicktime if you use mov. If you use the -f option it overrides the setting in the filename</dd> 
<dt><b>-q</b><i> num</i></dt> 
<dd>This option specifies the JPEG encoding quality as passed through to libjpeg. The default value is 80, <i>num</i> must lie within 24...100 inclusive (think of it as percentage values, although with a lossy compression algorithm like JPEG, keeping 100% of the original quality is of course not really possible).  </dd> 
<dt><b>-b</b><i> num</i></dt> 
<dd>This option specifies the size of the buffer (in kBytes) that yuv2lav allocates in order to store the compressed JPEG data in it. The default value (256k) is perfectly enough for 100% quality full sized PAL/NTSC, but if you want to compress Super-Mega-HDTV or if you are low on memory, you can use this option to suit your needs.  </dd> 
<dt><b>-m</b><i> num</i></dt> 
<dd>This is the maximum size (in MB) per file. Normally this depends on the output file type.  </dd> 
<dt><b>-I</b><i> num</i></dt> 
<dd>Force a specific interlacing type. 0 means no interlacing, 1 means top-field-first, 2 means bottom-field-first.  </dd> 
<dt><b>-w</b><i> file</i></dt> 
<dd>This is the WAV file containing audio data to be combined with the video stream into the output file.  </dd> 
<dt><b>-v</b><i> num</i></dt> 
<dd>Verbosity level. 0 means only print error messages, 2 prints full debug output.  </dd> 
<dt><b>-?</b></dt> 
<dd>Display a synopsis of the command syntax.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>lav2yuv movie.avi | yuv2lav -fq -q 30 lowbitrate.qt</dt> 
<dd>would recompress movie.avi as a low bit rate Quicktime file.</dd> 
<dt>lavpipe input.pli | yuv2lav -q80 output.avi</dt> 
<dd>would save the movie assembled by lavpipe as a single AVI file.  </dd>
</dl> <h2>BUGS</h2>
<p>If you experience any problems with this tool, please feel free to contact the developers (see below).</p>
 <h2>AUTHOR</h2>
<p>This man page was written by pHilipp Zabel. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i> <br/> For more info, see our website at <br/> <i>http://mjpeg.sourceforge.net/</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), <b><a href="/docs/linux/man/1-lavplay/">lavplay</a></b>(1), <b><a href="/docs/linux/man/1-lavrec/">lavrec</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1)</p>
