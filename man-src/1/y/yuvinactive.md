---

title: "yuvinactive(1)"
name: "yuvinactive"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvinactive/"
description: "yuvinactive – Set a part of the video to a defined state"
---

<p>yuvinactive – Set a part of the video to a defined state</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvinactive [options] &lt;/dev/stdin &gt;/dev/stdout</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvinactive</b> operates with a area (rectangle) you define. By default is sets it to really black. But you can tell tell yuvinactive to darken the area, or fill it with a certain color. It can also make the content of the area unreadable, like extreme softening of the area. Or copy the surrounding area into the the specified area. You usually have to use the -i option which sets the area in which yuvinactive will work. If no additional option is given yuvinactive stet the area to black. But you can use the <b>-d -s -a -c options</b> to tell yuvinactive that it shall do something different with that area. You can only use one additional option. yuvinactive was built to remove unwanted things like a logo, from the movie.</p>
 <h2>OPTIONS</h2>
<p><b>lav2yuv</b> accepts the following options:</p>

<dl> 
<dt><b>-h</b></dt> 
<dd>Some help output</dd> 
<dt><b>-i</b><i>XxY+XOFF+YOFF</i></dt> 
<dd>Specifies the area yuvinactive shall work with. With this option the area is set to black. There are no restrictions because of interlacing.</dd> 
<dt><b>-d</b><i> num</i></dt> 
<dd>How much darker the area should be compared to the original color. This is done by setting a lower value for the luma. The value is in percent from the original luma.</dd> 
<dt><b>-s</b><i> num</i></dt> 
<dd>Here you specify a certain color in the yuv format.</dd> 
<dt><b>-a</b><i> num</i></dt> 
<dd>With this option the program uses on pixel and averages the surrounding pixels with the same color to make the original less readable. The number tells the the program how much pixels around the original pixel should be overwritten with the same color. You have to use a even number here</dd> 
<dt><b>-c</b><i> num</i></dt> 
<dd>Sets the number of surrounding pixels yuvinactive should use to copy them into the given area. You have to use a even number here. yuvinactive uses the lines above and below the specified area for copying them into the area.  </dd>
</dl> <h2>BUGS</h2>
<p>Right, there are bugs hidden. The thing is not well tested, and not every option might work. yuvinactive is in the first state of becoming a useful program.</p>
 <h2>AUTHOR</h2>
<p>This man page was originally written by Bernhard Praschinger. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1), <b><a href="/docs/linux/man/1-yuvplay/">yuvplay</a></b>(1), <b><a href="/docs/linux/man/1-yuvmedianfilter/">yuvmedianfilter</a></b>(1)</p>
