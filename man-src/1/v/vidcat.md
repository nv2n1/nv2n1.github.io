---
title: "vidcat(1)"
name: "vidcat"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vidcat/"
description: "vidcat – capture a frame from a video4linux device"
---

<p>vidcat – capture a frame from a video4linux device</p>
 <h2>SYNOPSIS</h2>
<pre><code>vidcat [-h?blgV] [-d &lt;device&gt;] [-f jpeg|ppm|png] [-i tv|comp1|com1|s-video] [-n pal|ntsc|secam] [-q &lt;1..100&gt;] [-s WIDTHxHEIGHT] [-o &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>vidcat</i> captures a frame from a video4linux device and writes the result to the standard output device. With the following options you can define output format, size etc..</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d device</dt> 
<dd>Use an alternate v4l device, '/dev/video' is the default device.</dd> 
<dt>-b</dt> 
<dd>This applies only to PPM output. With this option the PPM ouput is written in binary mode.</dd> 
<dt>-f ppm|jpeg|png|yuv4mpeg</dt> 
<dd>Define the file format to use for the output stream. The default is &quot;jpeg&quot;.</dd> 
<dt>-g</dt> 
<dd>Use greyscale instead of RGB24 for the output data.</dd> 
<dt>-i tv|comp1|comp2|s-video</dt> 
<dd>Set the input channel to use. The default value is none, which means the preset of the device is used.</dd> 
<dt>-l</dt> 
<dd>Loops until CTRL+C is pressed. This is the default for the YUV4MPEG output.</dd> 
<dt>-n pal|ntsc|secam</dt> 
<dd>Select the input norm for the grabbing device. The default value is none.</dd> 
<dt>-o file</dt> 
<dd>Use the named file for output instead of standard out.</dd> 
<dt>-p c|g|y|Y</dt> 
<dd>Set the palette to use: c = RGB24, g=GREY, y=YUV420P, Y=YUV422P.</dd> 
<dt>-q 1..100</dt> 
<dd>Set the quality for JPEG output. The value could be a number between 1 and 100. The default value is 80.</dd> 
<dt>-s WIDTHxHEIGHT</dt> 
<dd>Define the size of the output frame in pixels. The default setting is 320x240.</dd> 
<dt>-V</dt> 
<dd>Show version number and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Rasca <br/> http://home.pages.de/~rasca/ <br/> VIDCAT is published under the GNU General Public License</p>
