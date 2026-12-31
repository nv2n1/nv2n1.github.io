---
title: "oggslideshow(1)"
name: "oggslideshow"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggslideshow/"
description: "oggSlideshow – creates slideshows from pictures"
---

<p>oggSlideshow – creates slideshows from pictures</p> <h2>SYNOPSIS</h2>
<pre><code>oggSlideshow [options] picture1 [ picture2 [...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>oggSlideshow</b> creates a theora video from a number of pictures in JPEG‐ or PNG‐format with different visual effects.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>Sets the size of the video frame. The size is given as <b>&lt;width&gt;x&lt;height&gt;</b> The default size is set to 480x320. <p><i>Example: -s 320x240</i></p>  </dd> 
<dt>-f</dt> 
<dd>Sets the frame rate of the video. This is given by the pictures per second. The default frame rate is 24 pictures per second. <p><i>Example: -f 16</i></p>  </dd> 
<dt>-o</dt> 
<dd>Sets the output file name of the created video. The default name is slideshow.ogv. <p><i>Example: -o myShow.ogv</i></p>  </dd> 
<dt>-l</dt> 
<dd>Sets the presentation time (length) of one picture. So if your have 10 pictures and specify a length of 10 seconds, then your overall video length is 1:40 (100 seconds). <p><i>Example: -l 10</i></p>  </dd> 
<dt>-d</dt> 
<dd>Sets the datarate in byte per seconds for the video encoder. This more meant to be a upper threshold. So the file may be smaller than assumed. <p><i>Example: -d 1024000</i></p>  </dd> 
<dt>-t</dt> 
<dd>Sets the presentation type, as shown above. Actually types are: <p><b>kb:</b> <br/> Ken Burns effect (default)</p> <p><b>cf:</b> <br/> Picture crossfade for changeover</p> <p><b>p:</b> <br/> Plain picture presentation</p> <p><b>bl:</b> <br/> Bluring at changeover</p> <p><i>Example: -t p</i></p>  </dd> 
<dt>-e</dt> 
<dd>Enables the reframing. In case a picture does not match the aspect ratio of the video frame, it can be &quot;reframed&quot;, which means black borders are inserted. This option is only useful with the Ken Burns effect (option -t kb). The pictures are automatically &quot;reframed&quot; with the other two slideshow types to match the aspect ratio. <p><i>Example: -e</i></p>  </dd> 
<dt>-x</dt> 
<dd>Overwrite an existing output file without warning.  </dd> 
<dt>-r</dt> 
<dd>Enables the resampling to a certain value. This is really only for experts and may not be available with newer version of oggSlideshow. <p>To understand this option you need some more internal information: The picture is loaded by the gd lib. So the transformation from png or jpeg to a plain RGBA is done here. The second reason for using gd is the great resizing facilities as pictures are often much bigger than the video frame. OggSlideshow can handle pictures from 0.5 to 2 times of the video frame width and height best, as it uses a linear pixel interpolation. With the resizing feature of gd, oggSlideshow reads pictures with a size &quot;near&quot; to the video output size and can then operate with that picture. This produces a very good quality output, as you can see above.</p> <p>The value given with this option is the factor the picture is read in in respect of the video frame size. When the video frame size is 320x240 and the resample factor is 1.2 than the picture that is read is resized to 384x288. Specially for the ken burns effect this is important as the sliding is done on a picture bigger than the video frame size.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>oggSlideshow -l3 -tp -d1024000 -s480x320 -o demo-plain.ogv &lt;picture1.jpg&gt; &lt;picture2.jpg&gt; ...</i></p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
