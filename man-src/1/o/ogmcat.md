---

title: "ogmcat(1)"
name: "ogmcat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogmcat/"
description: "ogmcat – Concatenate several OGG/OGM files into one big OGG/OGM file"
---

<p>ogmcat – Concatenate several OGG/OGM files into one big OGG/OGM file</p> <h2>SYNOPSIS</h2>
<pre><code>ogmcat [options] -o outname inname1 [inname2 [inname3 ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>ogmcat does NOT work at the moment. It is work in progress. I included it</b> <b>just out of laziness (otherwise I'd have to remove it from the</b> <b>Makefile/configure stuff prior to releasing this version).</b></p>
<p><b>ogmcat</b> can be used to concatenate several OGG/OGM files into one big file if they are of the same type. For a more in-depth description refer to the <b>LIMITATIONS</b> section.</p>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>outname</i></dt> 
<dd>Output to '<i>outname</i>'.</dd> 
<dt>inname1</dt> 
<dd>Use '<i>inname1</i>', '<i>inname2</i>' etc as the sources.</dd> 
<dt><b>-m</b>, <b>--manualsync</b> <i>n</i></dt> 
<dd>Specifies a manual sync value in ms that will be added to each stream's presentation timestamps along with the value calculated by the chosen sync algorithm (see the <b>-s</b> option). This option can be used for each input file although it has no effect if used for the first one as well.</dd> 
<dt><b>-s</b>, <b>--sync</b> <i>nr</i></dt> 
<dd>Uses sync mode <i>nr</i>. Valid values are 0 - 4. The default value is shown on <b>ogmcat</b>'s help screen.</dd> 
<dt><b>-n</b>, <b>--nosafetychecks</b></dt> 
<dd>Disable the safety checks made prior to the concatenating. The resulting file may be unplayable. See the <b>LIMITATIONS</b> section for further details.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose and show each OGG packet. Can be used twice to increase verbosity.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Concatenating streams is difficult at the best and might even be impossible. Therefore <b>ogmcat</b> makes very strict comparisons between the streams contained in the input files. The checks done include:</p>
<dl> 
<dt>*</dt> 
<dd>general: All streams with the same serial number must be of the same type (video, audio, Vorbis audio or text streams).</dd> 
<dt>*</dt> 
<dd>general: If a stream exists in one file it <b>must</b> in the other files as well.</dd> 
<dt>*</dt> 
<dd>video streams: The codec FourCC, width, height and FPS must match.</dd> 
<dt>*</dt> 
<dd>Vorbis streams: The sample rate and the number of channels must match.</dd> 
<dt>*</dt> 
<dd>other audio streams: The codec ID, sample rate, bits per sample and number of channels must match.</dd> 
<dt>*</dt> 
<dd>text/subtitle streams: The 'time unit' must match.</dd>
</dl>
<p>The user can forcefully override the last four checks with the <b>-n</b> parameter. The checks marked as 'general' cannot be overridden this way.</p>
<p>Audio/video synchronization might not be ok in the resulting file even if the source files were perfectly in sync. The user can experiment with the <b>-s</b> parameter which causes <b>ogmcat</b> to use slightly different algorithms for calculating the granulepos values for the audio and text streams. The range of valid parameters will be printed on <b>ogmcat</b>'s help screen.</p>
<p>If none of the synchronization algorithms provided works correctly then the user can also manually add a synchronization offset using the <b>-m</b> option for each input file.</p> <h2>AUTHOR</h2>
<p><i>ogmcat</i> was written by Moritz Bunkus &lt;moritz@bunkus.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ogmmerge/">ogmmerge</a></b>(1), <b><a href="/docs/linux/man/1-ogminfo/">ogminfo</a></b>(1), <b><a href="/docs/linux/man/1-ogmdemux/">ogmdemux</a></b>(1), <b><a href="/docs/linux/man/1-ogmsplit/">ogmsplit</a></b>(1), <b><a href="/docs/linux/man/1-dvdxchap/">dvdxchap</a></b>(1)</p> <h2>WWW</h2>
<p>The newest version can always be found at <a href="http://www.bunkus.org/videotools/ogmtools/">&lt;http://www.bunkus.org/videotools/ogmtools/&gt;</a></p>
