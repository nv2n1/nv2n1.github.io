---

title: "lavtrans(1)"
name: "lavtrans"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lavtrans/"
description: "lavtrans – Convert MJPEG videos to other MJPEG video formats"
---

<p>lavtrans – Convert MJPEG videos to other MJPEG video formats</p>
 <h2>SYNOPSIS</h2>
<pre><code>lavtrans -o outputfile -f a|q|i|w [-i num] lavfile1 [lavfile2 ... lavfileN]</code></pre><h2>DESCRIPTION</h2>
<p><b>lavtrans</b> can be used to convert the recorded videos from one MJPEG &quot;container&quot; format to another one. It can also be used to split the streams, or do destructive edits.</p>
<p>Like all the other <b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1) lavtrans also accept a edit list file in place of actual video files. This allows it to be used to construct a stand-alone copy of the editted video sequence described in the editlist.</p>
<p>Note that lavtrans can only change the container type of MJPEG video, not the format. As such it is not possible to use it combine streams of different format.</p>
 <h2>OPTIONS</h2>
<p><b>lavtrans</b> accepts the following options:</p>

<dl> 
<dt><b>-f</b> [<b>a</b>|<b>q</b>|<b>m</b>|<b>i</b>|<b>w</b>]</dt> 
<dd>Specifies the output format that should be saved. <br/> a - output to AVI file <br/> q - output to Qicktime file <br/> i - output single JPEG images, <br/> w - output WAV file (sound only!)  </dd> 
<dt><b>-i</b><i> num</i></dt> 
<dd>Convert a single frame to a JPEG file.  </dd> 
<dt><b>-o</b><i> outputfile</i></dt> 
<dd>Specifies the name of the output file If you want as output single JPEG images the output file string must be a valid format string  </dd> 
<dt><i>filename</i></dt> 
<dd>Multiple filenames as input are acceped, also mixing of edit list files and other in video files.  </dd>
</dl> <h2>BUGS</h2>
<p>There seem to be problems with the transoding of large Quicktime movies. One other thing is that with interlaced movies only one field is extracted. So you get pictures with the full horizontal size and half vertical size.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Bernhard Praschinger. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavplay/">lavplay</a></b>(1)</p>
