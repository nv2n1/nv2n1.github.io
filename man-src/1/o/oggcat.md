---
title: "oggcat(1)"
name: "oggcat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggcat/"
description: "oggCat – concatenates two or more ogg files"
---

<p>oggCat – concatenates two or more ogg files</p> <h2>SYNOPSIS</h2>
<pre><code>oggCat [options] outfile.ogv file1.ogv file2.ogv [ file3.ogv [...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>oggCat</b> concatenates two or more ogg files (.ogv, .ogg or oga), that contain theora and/or vorbis streams.</p>
<p>The parameters of the resulting ogg file is defined by the first file in the concatenation list. The parameters can be changed by the options, explained below.</p>
<p>All subsequent files that does not match these file parameters are automatically transcoded.</p>
<p>A concatenation will fail in case that there are not enought streams available. This could happen e.g. if the first file consists of one audio and one video stream and the second file only carries a video stream.</p>
<p>If there is more than one video or audio stream within the file, the first stream is used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>Sets the size of the video frame. The size is given as <b>&lt;width&gt;x&lt;height&gt;.</b> At default, the video frame size is the size of the first video stream. <p><i>Example: -s 320x240</i></p>  </dd> 
<dt>-d</dt> 
<dd>Sets the datarate in byte per seconds for the video encoder (theora). This meant to be a upper threshold. So the file may be smaller than assumed. If not set, the datarate of the first file is used. <p><i>Example: -d 1024000</i></p>  </dd> 
<dt>-D</dt> 
<dd>Sets the datarate in byte per seconds for the audio encoder (vorbis). If not set, the datarate of the first file is used. <p><i>Example: -D 64000</i></p>  </dd> 
<dt>-f</dt> 
<dd>Sets the frame rate of the video with numinator and demoninator and is the pictures per second. If only one number is given, the denominator is set to 1. If not set, the framerate of the first file is used. <p><i>Example: -f 25:2</i></p>  </dd> 
<dt>-F</dt> 
<dd>Sets the sample frequency (sample rate) of the audio data in Hertz. If the sample frequency does not match the one with the original file, resamling is invoked. <p><i>Example: -F 32000</i></p>  </dd> 
<dt>-c</dt> 
<dd>Adds comments to the video (theora) stream. Comments are given by a pair of type and value in the form 'type=value'. More than one comment can be concatenated with a semicolon. It is recommended to use apostrophes as the command line may use the semicolon as a separator. <p><i>Example: -c 'AUTHOR=yorn;DATE=03.07.09'</i></p>  </dd> 
<dt>-C</dt> 
<dd>Adds comments to the audio (vorbis) stream. Comments are given by a pair of type and value in the form 'type=value'. More than one comment can be concatenated with a semicolon. It is recommended to use apostrophes as the command line may use the semicolon as a separator. <p><i>Example: -C 'AUTHOR=yorn;DATE=03.07.09'</i></p>  </dd> 
<dt>-q</dt> 
<dd>Specifies the video quality for the newly created stream. Valid values can be chosen between 0 and 63 (best). <p><i>Example: -q 63</i></p>  </dd> 
<dt>-rv</dt> 
<dd>Force to re-encode the video stream. This is sometimes necessary, if the video stream match in video parameters, but not in the theora version. In that case, reencoding the video stream helps creating good results.  </dd> 
<dt>-x</dt> 
<dd>Force to overwrite the output file, even if it exists. This is mainly helpful if the oggCat is server controlled.  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>oggCat concatFile.ogv myfile1.ogv myfile2.ogv myfile3.ogv</b></p>
<p>or</p>
<p><b>oggCat -o concatFile.ogv myfile1.ogv myfile2.ogv myfile3.ogv</b></p>
<p>This command creates a cancatenated file <i>concatFile.ogv</i> that consists of the three files myfile1.ogv, myfile2.ogv and myfile3.ogv</p>
<p><b>oggCat -s320x240 -q63 concatFile.ogv myfile1.ogv myfile2.ogv myfile3.ogv</b></p>
<p>This command connects the three files myfile[1-3].ogv to a file named concatFile.ogv with the video frame size of 320x240 and the best quality available.</p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
