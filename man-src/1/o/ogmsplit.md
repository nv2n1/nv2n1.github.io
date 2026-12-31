---

title: "ogmsplit(1)"
name: "ogmsplit"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogmsplit/"
description: "ogmsplit – Split OGG/OGM files into several smaller OGG/OGM files"
---

<p>ogmsplit – Split OGG/OGM files into several smaller OGG/OGM files</p> <h2>SYNOPSIS</h2>
<pre><code>ogmsplit [options] inname</code></pre><h2>DESCRIPTION</h2>
<p><b>ogmsplit</b> can be used to easily split an OGM file after a given size. Several OGM files will be created that each start with a keyframe.</p>
<dl> 
<dt>inname</dt> 
<dd>Use '<i>inname</i>' as the source.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>out</i></dt> 
<dd>Use '<i>out</i>' as the base name. Ascending part numbers will be appended to it. Default is '<i>inname</i>'. Examples: <br/> 1) If <b>-o</b> <i>output.ogg</i> is given on the command line then <b>ogmsplit</b> will create <i>output-000001.ogg</i>, <i>output-000002.ogg</i> and so on. <br/> 2) If no <b>-o</b> option is given and the input's name is <i>movie.ogm</i> then <b>ogmsplit</b> will create <i>movie-000001.ogm</i> and so on.</dd>
</dl>
<p>The operation mode can be set with exactly one of <b>-s</b>, <b>-t,</b> <b>-c</b> or <b>-p</b>. The default mode is to split by size (<b>-s</b>).</p>
<dl> 
<dt><b>-s</b>, <b>--size</b> <i>size</i></dt> 
<dd>Size in MiB ( = 1024 * 1024 bytes) after which a new file will be opened (approximately). Default is 700MiB. Size can end in 'B' to indicate 'bytes' instead of 'MiB'.</dd> 
<dt><b>-t</b>, <b>--time</b> <i>time</i></dt> 
<dd>Split after the given elapsed time (approximately). '<i>time</i>' takes the form <i>HH:MM:SS.sss</i> or simply <i>SS</i>(.<i>sss</i>), e.g. 00:05:00.000 or 300.000 or simply 300.</dd> 
<dt><b>-c</b>, <b>--cuts</b> <i>cuts</i></dt> 
<dd>Produce output files as specified by <i>cuts</i>, a list of slices of the form &quot;<i>start</i>-<i>end</i>&quot; or &quot;<i>start</i>+<i>length</i>&quot;, separated by commas. If <i>start</i> is omitted, it defaults to the end of the previous cut. <i>start</i> and <i>end</i> take the same format as the arguments to <b>-t</b>.</dd> 
<dt><b>-n</b>, <b>--num</b> <i>num</i></dt> 
<dd>Don't create more than <i>num</i> separate files. The last one may be bigger than the desired size. Default is an unlimited number of files. Can only be used with <b>-s</b> or <b>-t</b>.</dd> 
<dt><b>--frontend</b></dt> 
<dd>Frontend mode. Progress output will be terminated by \n instead of \r.</dd> 
<dt><b>-p</b>, <b>--print-splitpoints</b></dt> 
<dd>Only print the key frames and the number of bytes encountered before each. Useful to find the exact splitting point.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose and show each OGG packet. Can be used twice to increase verbosity.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>CHAPTER INFORMATION</h2>
<p><b>ogmsplit</b> correctly handles chapter information. During the first pass the chapter information, if any is present, will be adjusted to match the output files generated. Chapters that are not contained in the current output file are removed entirely. The other chapters are renumbered to start at 1, and their timestamps will be recalculated. <br/> Example: If your source file contains these four chapters:</p>
<p>CHAPTER01=00:00:00.000 <br/> CHAPTER01NAME=Chapter 01 <br/> CHAPTER02=00:10:00.000 <br/> CHAPTER02NAME=Chapter 02 <br/> CHAPTER03=00:20:00.000 <br/> CHAPTER03NAME=Chapter 03 <br/> CHAPTER04=00:25:00.000 <br/> CHAPTER04NAME=Chapter 04</p>
<p>and you split after 15 minutes, then the first output file will only contain the first two chapters as shown above, and the second output file will contain the following two chapters and the remaining part of the first:</p>
<p>CHAPTER01=00:00:00.000 <br/> CHAPTER01NAME=Chapter 02 (continued) <br/> CHAPTER02=00:05:00.000 <br/> CHAPTER02NAME=Chapter 03 <br/> CHAPTER03=00:10:00.000 <br/> CHAPTER03NAME=Chapter 04</p>
<p>Note that only variable names are changed, not the chapter names themselves. The exception is the first chapter of the second and following files where &quot;(continued)&quot; is appended in order to indicate that this is not the start of this chapter. If you want to change them as well you'll have to remerge the resulting file with a new chapter file.</p> <h2>AUTHOR</h2>
<p><i>ogmsplit</i> was written by Moritz Bunkus &lt;moritz@bunkus.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ogmmerge/">ogmmerge</a></b>(1), <b><a href="/docs/linux/man/1-ogminfo/">ogminfo</a></b>(1), <b><a href="/docs/linux/man/1-ogmdemux/">ogmdemux</a></b>(1), <b><a href="/docs/linux/man/1-ogmcat/">ogmcat</a></b>(1), <b><a href="/docs/linux/man/1-dvdxchap/">dvdxchap</a></b>(1)</p> <h2>WWW</h2>
<p>The newest version can always be found at <a href="http://www.bunkus.org/videotools/ogmtools/">&lt;http://www.bunkus.org/videotools/ogmtools/&gt;</a></p>
