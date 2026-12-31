---
title: "oggcut(1)"
name: "oggcut"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggcut/"
description: "oggCut – extracts parts of an ogg file (.ogv, .ogg and .oga)"
---

<p>oggCut – extracts parts of an ogg file (.ogv, .ogg and .oga)</p> <h2>SYNOPSIS</h2>
<pre><code>oggCut [options] inputfile outputfile</code></pre><h2>DESCRIPTION</h2>
<p><b>oggCut</b> creates a new ogg file named <b>outputfile</b> as a subpart of the original file named <b>inputfile</b></p>
<p>oggCut is able to cut video (theora) only files, audio (vorbis) only files or files with both video and audio streams.</p>
<p>The start and end time for the cut area must be given in milliseconds with the options -s and -e.</p>
<p>As a video stream consists of I‐frames (which are full pictures) and P‐frames (which are delta pictures to the leading I‐frame) the oggCut algorithm searches for the first I‐frame. If a video file would start with a p‐frame, the player is not able to interpret this picture, as the leading I‐frame (on where it is based) is not available. oggCut starts the I‐frame search at the start time given by the -s option. So expect a shorter video time than the calculated seconds for the new file.</p>
<p>oggCut does not do any reencoding, therefore the output quality is completely the same as from the input file.</p>
<p>For those involved into the ogg container format: The file is cut on packet basis, not on page basis.</p>
<p>There is another tool called oggCut out in the internet with a different synopis. This one has not been written by the author of this tool you are actually using.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>Cut start position in ms. If the input file is a video file, the cut area starts with the next keyframe found. Default: 0 <p><i>Example: -s 5000</i></p>  </dd> 
<dt>-l</dt> 
<dd>Length of the cut area in ms. If -e is also given, the length is ignored. <p><i>Example: -l 10000</i></p>  </dd> 
<dt>-e</dt> 
<dd>Cut end position in ms. If -l is also used, the end position is preferred. If the end position is set to -1, the end of the stream is assumed. <p>Default: -1</p> <p><i>Example: -e 20000</i></p>  </dd> 
<dt>-i</dt> 
 
<dt>-o</dt> 
<dd>Input file and output file set (alternative). These parameters can be used alternatively. They are overwritten by the arguments after the options. If there is one argument given, it is used as the input file (and overwrites a file given with -i). If there are two arguments, the input and output files from the -i and -o option values are overwritten.  </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>oggCut -s 1000 -e 21000 myVideo.ogv myOutput.ogv</i></p>
<p>Creates a new video called myOutput.ogv from the video myVideo.ogv starting after 1 second ending after 21 seconds</p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
