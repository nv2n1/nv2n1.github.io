---

title: "ogmdemux(1)"
name: "ogmdemux"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogmdemux/"
description: "ogmdemux – Extract streams from OGG/OGM files into separate files"
---

<p>ogmdemux – Extract streams from OGG/OGM files into separate files</p> <h2>SYNOPSIS</h2>
<pre><code>ogmdemux [options] inname</code></pre><h2>DESCRIPTION</h2>
<p>This program extracts all or only some streams from an OGM and writes them to separate files.</p>
<dl> 
<dt><i>inname</i></dt> 
<dd>Use '<i>inname</i>' as the source.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>out</i></dt> 
<dd>Use '<i>out</i>' as the base for destination file names. '-v1', '-v2', '-a1', '-t1'... will be appended to this name. Default: use '<i>inname</i>'.</dd> 
<dt><b>-a</b>, <b>--astream</b> <i>n</i></dt> 
<dd>Extract specified audio stream. Can be used more than once. Default: extract all streams.</dd> 
<dt><b>-d</b>, <b>--vstream</b> <i>n</i></dt> 
<dd>Extract specified video stream. Can be used more than once. Default: extract all streams.</dd> 
<dt><b>-t</b>, <b>--tstream</b> <i>n</i></dt> 
<dd>Extract specified text stream. Can be used more than once. Default: extract all streams.</dd> 
<dt><b>-na</b>, <b>--noaudio</b></dt> 
<dd>Don't extract any audio streams.</dd> 
<dt><b>-nv</b>, <b>--novideo</b></dt> 
<dd>Don't extract any video streams.</dd> 
<dt><b>-nt</b>, <b>--notext</b></dt> 
<dd>Don't extract any text streams. Default: extract all streams.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Extract the raw streams only. Default: extract to useful formats (AVI, WAV, OGG, SRT...).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-V</b>,<b> --version</b></dt> 
<dd>Show version number.</dd>
</dl> <h2>NOTES</h2>
<p>What works:</p>
<dl> 
<dt>*</dt> 
<dd>Extraction of the following formats is fully supported including writing the stream contents to useful container formats: <br/> video -&gt; AVI <br/> Vorbis -&gt; OGG/Vorbis <br/> PCM -&gt; WAV <br/> text -&gt; text files (SRT subtitle format)</dd> 
<dt>*</dt> 
<dd>All other audio streams (MP3, AC3) are just copied 1:1 into output files. MP3 and AC3 files should be usable. Others might not.</dd>
</dl>
<p>What not works:</p>
<dl> 
<dt>*</dt> 
<dd>Headers created by older OggDS (DirectShow) filter versions are not supported (and probably never will be).</dd>
</dl> <h2>AUTHOR</h2>
<p><i>ogmdemux</i> was written by Moritz Bunkus &lt;moritz@bunkus.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ogmmerge/">ogmmerge</a></b>(1), <b><a href="/docs/linux/man/1-ogmsplit/">ogmsplit</a></b>(1), <b><a href="/docs/linux/man/1-ogminfo/">ogminfo</a></b>(1), <b><a href="/docs/linux/man/1-ogmcat/">ogmcat</a></b>(1), <b><a href="/docs/linux/man/1-dvdxchap/">dvdxchap</a></b>(1)</p> <h2>WWW</h2>
<p>The newest version can always be found at <a href="http://www.bunkus.org/videotools/ogmtools/">&lt;http://www.bunkus.org/videotools/ogmtools/&gt;</a></p>
