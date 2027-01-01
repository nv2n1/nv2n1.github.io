---
title: "oggTranscode(1)"
name: "oggtranscode"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggtranscode/"
description: "oggTranscode – transcodes ogg files in multiple ways"
---

<p>oggTranscode – transcodes ogg files in multiple ways</p> <h2>SYNOPSIS</h2>
<pre><code>oggTranscode [options] inputfile.ogv outputfile.ogv</code></pre><h2>DESCRIPTION</h2>
<p><b>oggTranscode</b> can resize an ogg file (ogg, oga or ogv) in multiple ways: It can change the video frame size, change datarate for the video and/or audio streams contained in the ogg file and it can also change the video frame rate or audio sample rate.</p>
<p>Additionally, since version 0.8 <b>oggTranscode</b> can add any ogg comment and png‐pictures with an alpha channel can be rendered into the video at any time period before and after the resizing process.</p>
<p><b>oggTranscode</b> was previously called <b>oggResize.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>Sets the size of the video frame. The size is given as <b>&lt;width&gt;x&lt;height&gt;.</b> At default, the video frame size keeps the same. <p><i>Example: -s 320x240</i></p>  </dd> 
<dt>-d</dt> 
<dd>Sets the datarate in byte per seconds for the video encoder (theora). This meant to be a upper threshold. So the file may be smaller than assumed. If not set, the datarate of the original stream is used. <p><i>Example: -d 1024000</i></p>  </dd> 
<dt>-D</dt> 
<dd>Sets the datarate in byte per seconds for the audio encoder (vorbis). If not set, the datarate of the original stream is used. <p><i>Example: -D 64000</i></p>  </dd> 
<dt>-f</dt> 
<dd>Sets the frame rate of the video with numinator and demoninator and is the pictures per second. If only one number is given, the denominator is set to 1. If not set, the framerate of the original video is used. <p><i>Example: -f 25:2</i></p>  </dd> 
<dt>-F</dt> 
<dd>Sets the sample frequency (sample rate) of the audio data in Hertz. If the sample frequency does not match the one with the original file, resamling is invoked. <p><i>Example: -F 32000</i></p>  </dd> 
<dt>-c</dt> 
<dd> <p>Adds comments to the video (theora) stream. Comments are given by a pair of type and value in the form 'type=value'. More than one comment can be concatenated with a semicolon. It is recommended to use apostrophes as the command line may use the semicolon as a separator.</p> <p><i>Example: -c 'AUTHOR=yorn;DATE=03.07.09'</i></p>  </dd> 
<dt>-C</dt> 
<dd>Adds comments to the audio (vorbis) stream. Comments are given by a pair of type and value in the form 'type=value'. More than one comment can be concatenated with a semicolon. It is recommended to use apostrophes as the command line may use the semicolon as a separator. <p><i>Example: -C 'AUTHOR=yorn;DATE=03.07.09'</i></p>  </dd> 
<dt>-q</dt> 
<dd>Specifies the quality for the resizing process. Values can be chosen between 1 (best quality, with slight bluring) and 6 (worst quality). The default value is 2. <p><i>Example: -q1</i></p>  </dd> 
<dt>-p</dt> 
<dd>This option is meant to help creating a preview of a film. The number given with this option defines the number of frames, that are omitted. E.g. if a film has 24 frames per second and -p24 is given, the newly created video shows the video 24 times faster as only every 24th frame is used. This option can be combined with the option -f to control the framerate. With both options nice video previews can be created. If -p is used, the audio stream is ignored. <p><i>Example: -p 24</i></p>  </dd> 
<dt>-a</dt> 
<dd>Adds a picture to the video frame before it is resized. The expression for the picture appearances: <p><b>&lt;picture1.png&gt;[,&lt;startTime&gt;[,&lt;endTime&gt;[,s]]]</b></p> <p><b>startTime</b> in seconds - value can be a floating point. Default <b>startTime</b> is 0</p> <p><b>endTime</b> in seconds - value can be a floating point. default <b>endTime</b> is -1, which is the end of the stream duration</p> <p>default <b>s</b> ist not set. If <b>s</b> is set, the picture slides in smoothly.</p> <p>More than one picture can be included. To concatenate the expressions use the colon. If the appearance time overlap, the pictures are placed on one another, so the last picture is the uppest layer.</p> <p><i>Example: -a etwas.png,2,7,s:etwasneues.png,5,10</i></p>  </dd> 
<dt>-A</dt> 
<dd>Adds a picture to the video frame after it is resized. <p>The syntax follows the same expression as with option -a.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>oggTranscode -s320x240 -d512000 orig.ogv new.ogv</i></p>
<p>Converts a the video <b>orig.ogv</b> to the video <b>new.ogv</b> with the new frame size 320x240. If there was an audio stream within the orig.ogv file, it is copied into the new file.</p>
<p><i>oggTranscode -D64000 -F16000 -N1 orig.ogv new.ogv</i></p>
<p>Converts only the audio stream of file <b>orig.ogv</b> to a sample rate of 16kHz, a datarate of 64 kBit/s and a mono channel. The video stream is copied as is.</p>
<p><i>oggTranscode -s300x200 -D32000 -d1024000 -A etwas.png,2,7,s:etwasneues.png,5,10 orig.ogv new.ogv</i></p>
<p>Converts the audio and video stream and adds the alpha channel picture <b>etwas.png</b> to the video from second 2 to second 7 with a smooth fade in and fade out. Additionally the alpha channel picture <b>etwasneues.png</b> is placed on top of the video frame from second 5 to second 10 without any fading.</p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
