---

title: "ogminfo(1)"
name: "ogminfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogminfo/"
description: "ogminfo – Print information about streams in OGG/OGM files"
---

<p>ogminfo – Print information about streams in OGG/OGM files</p> <h2>SYNOPSIS</h2>
<pre><code>ogminfo [options] inname</code></pre><h2>DESCRIPTION</h2>
<p>This program lists all streams contained in an OGM including information about the codecs used.</p>
<dl> 
<dt>inname</dt> 
<dd>Use '<i>inname</i>' as the source.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose and show each OGG packet. See the section '<b>VERBOSITY LEVELS</b>' for details.</dd> 
<dt><b>-s</b>, <b>--summary</b></dt> 
<dd>Will print a short summary for each stream including the total size in bytes, the bitrate, the number of packets/frames and the length in seconds. This requires the parsing of the complete file.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage information.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>VERBOSITY LEVELS</h2>
<p>The <b>-v</b> option can be used to increase <b>ogminfo</b>'s verbosity level and print more information about the current file.</p>
<dl> 
<dt>level 0</dt> 
<dd>will print only the streams it finds and their types.</dd> 
<dt>level 1</dt> 
<dd>will also print each stream's header and comment packets' contents. These two modes will not process the whole file (as opposed to all other modes) if the comment packets are placed correctly.</dd> 
<dt>level 2</dt> 
<dd>will print a line for each OGG packet it encounters containing the stream the packet belongs to, the payload size, the packet's granulepos, the packet's number, its start time, its end time and several flags. The flags may include 'sync_ok' or 'OUT_OF_SYNC' which indicates whether the packet's placement in the file is correct according to its granulepos. Other flags are 'IS_SYNCPOINT' or 'EOS'. <br/> level 2 and above automatically imply <b>--summary</b>.</dd> 
<dt>level 3</dt> 
<dd>also prints a line whenever a new OGG page was read completely along with the page's exact position in the file it was read from.</dd> 
<dt>level 4</dt> 
<dd>will dump the complete stream_header structure found in the header packet for any non-Vorbis stream.</dd>
</dl>
<p>The levels 3 and 4 are intended for debugging purposes only.</p> <h2>NOTES</h2>
<p>What works:</p>
<dl> 
<dt>*</dt> 
<dd>OGM with Vorbis audio, 'normal' video (like DivX etc.), audio streams (PCM, MP3 etc.), text streams (subtitles).</dd>
</dl>
<p>What not works:</p>
<dl> 
<dt>*</dt> 
<dd>Headers created by older OggDS (DirectShow) filter versions are not supported (and probably never will be).</dd>
</dl> <h2>AUTHOR</h2>
<p><i>ogminfo</i> was written by Moritz Bunkus &lt;moritz@bunkus.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ogmmerge/">ogmmerge</a></b>(1), <b><a href="/docs/linux/man/1-ogmsplit/">ogmsplit</a></b>(1), <b><a href="/docs/linux/man/1-ogmdemux/">ogmdemux</a></b>(1), <b><a href="/docs/linux/man/1-ogmcat/">ogmcat</a></b>(1), <b><a href="/docs/linux/man/1-dvdxchap/">dvdxchap</a></b>(1)</p> <h2>WWW</h2>
<p>The newest version can always be found at <a href="http://www.bunkus.org/videotools/ogmtools/">&lt;http://www.bunkus.org/videotools/ogmtools/&gt;</a></p>
