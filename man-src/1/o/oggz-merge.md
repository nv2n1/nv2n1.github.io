---

title: "oggz-merge(1)"
name: "oggz-merge"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-merge/"
description: "oggz-merge – Merge Ogg files together, interleaving pages in order of presentation time."
---

<p>oggz-merge – Merge Ogg files together, interleaving pages in order of presentation time.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-merge [-o filename | --output filename ] filename ...</p><p>oggz-merge [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-merge</b> merges Ogg files together, interleaving pages in order of presentation time. It correctly interprets the granulepos timestamps of Ogg CELT, CMML, Dirac, FLAC, Kate, Opus, PCM, Speex, Theora, Vorbis and VP8 bitstreams. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.</p>

<p>For example, if you have an Ogg Theora video file, and its soundtrack stored separately as an Ogg Speex audio file, and you can use <b>oggz-merge</b> to create a single Ogg file containing the video and audio, interleaved together in parallel.</p>

<p>Similarly, using <b>oggz-merge</b> on a collection of Ogg Vorbis audio files will create a big Ogg file with all the songs in parallel, ie. interleaved for simultaneous playback. Such a file is proper Ogg, but not &quot;Ogg Vorbis I&quot; -- the Ogg Vorbis I specification defines an Ogg Vorbis file as an Ogg file containing only one Vorbis track at a time (ie. no parallel multiplexing). Many music players (which use libvorbisfile) aren't designed to play multitrack Ogg files. In general however, video players, and anything built on a multimedia framework (like GStreamer, DirectShow etc.) will probably be able to handle such files.</p>

<p>If you want to create a file containing some Ogg files sequenced one after another, then you should simply concatenate them together using <b>cat</b>. In Ogg this is called &quot;chaining&quot;. If you cat Ogg Vorbis I audio files together, then the result will also be a compliant Ogg Vorbis file.</p>
 <h2>Options</h2>
<p><b>oggz-merge</b> accepts the following options:</p>
 <h3>Miscellaneous options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b> instead of printing it to standard output.  </dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Merge pages of audio.oga and video.ogv:</p>

<p>oggz merge -o output.ogv audio.oga video.ogv</p>
 <h2>AUTHOR</h2>
<p>Conrad Parker September 21, 2004;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>cat</b><b>(1)</b>, <b>oggz-rip</b><b>(1)</b>, <b>oggz-dump</b><b>(1)</b>, <b>oggz-diff</b><b>(1)</b>, <b>hogg</b><b>(1)</b></p>
