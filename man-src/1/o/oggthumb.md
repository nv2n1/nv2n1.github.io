---
title: "oggthumb(1)"
name: "oggthumb"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggthumb/"
description: "oggThumb – creates thumbnails from an ogg video file"
---

<p>oggThumb – creates thumbnails from an ogg video file</p> <h2>SYNOPSIS</h2>
<pre><code>oggThumb [options] file1.ogv [ file2.ogv [ file3.ogv [...] ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>oggThumb</b> creates Thumbnails from one or more ogg video files, at a given time position or a given frame number. It is also possible to create a series of thumbnails at different time or frame positions. The pictures can be created in JPG or PNG format and can be resized to any given size.</p>
<p>The default naming of each thumbnail series follows the following rule:</p>
<p><i>&lt;filename_without_extension&gt;_x.&lt;picture_extension&gt;</i></p>
<p>Where x starts with 0 and is incremented with every created thumbnail. So the thumbnails are successively numbered by the appearance order. This is even valid, if time positions and frame numbers are mixed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-t</dt> 
<dd>Time at which a thumbnail should be created. More than one thumbnail time can be concatenated by commas. The times can be set by integer or floating point values in seconds. If the time is not exactly matching, the next frame is used. The times don't have to be sorted incrementally. <p><i>Example: -t 12.4,14.157,13.23</i></p>  </dd> 
<dt>-f</dt> 
<dd>Number of a frame that should be created as a thumbnail. More than one thumbnail frame can be concatenated by commas. The frame numbers must be an integers. The frame numbers don't have to be sorted incrementally. <p><i>Example: -f 12000,13000,11000</i></p>  </dd> 
<dt>-s</dt> 
<dd>Picture output size. The thumbnail is created in the size given as &lt;width&gt;x&lt;height&gt;. If you want to include the thumbnails into your webpage and you need to have a fixed width but dynamic height, you can set the dynamic axis to 0. So the aspect ratio of the video frame is kept. This is the same for setting width or height to 0. <p><i>Example: -s 0x100</i></p>  </dd> 
<dt>-o</dt> 
<dd>Output format. This can be png or jpg. The default is jpg. <p><i>Example: -o png</i></p>  </dd> 
<dt>-n</dt> 
<dd>Alternative thumbnail picture name. The % can be used within the name to indicate the counter placeholder. <p>In case of more than one video file, the counter continuous throughout the different videos, so that the pictures are not overwritten.</p> <p>If the name has an extension. This extension is used to identify the output picture format.</p> <p><i>Example: -n myNo_%_thumb</i></p>   </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>oggThumb -t 10.3,22.4,31.9,43.4,59.4 -f 1200 -s 0x100 myFile.ogv</i></p>
<p><i>oggThumb -f 200,400,300,100 -t 3.54 -n %_thumb.png myfile.ogv mysecondfile.ogv</i></p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
