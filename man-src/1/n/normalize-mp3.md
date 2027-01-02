---
title: "normalize-mp3(1)"
name: "normalize-mp3"
section: "1"
letter: "n"
url: "/docs/linux/man/1-normalize-mp3/"
description: "normalize-mp3 – adjust levels of mp3 or ogg files by running normalize-audio(1), then re-encoding"
---

<p>normalize-mp3 – adjust levels of mp3 or ogg files by running normalize-audio(1), then re-encoding</p> <h2>SYNOPSIS</h2>
<pre><code>normalize-mp3 [OPTION]... [FILE]... normalize-ogg [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Normalize volume of mp3 or ogg files by decoding, running normalize, and re-encoding. This requires as much extra disk space as the largest mp3 or ogg file, decoded. Note that for batch and mix mode, all files must be decoded, so there must be enough disk space for the decoded copies of all specified mp3 and ogg files.</p>
<dl> 
<dt><b>--ogg</b></dt> 
<dd>Convert files to OGG, regardless of original format</dd> 
<dt><b>--mp3</b></dt> 
<dd>Convert files to MP3, regardless of original format</dd> 
<dt><b>--bitrate</b> BR</dt> 
<dd>Set bitrate of re-encoded file (default 128)</dd> 
<dt><b>--tmpdir</b> TMP</dt> 
<dd>Put temporary WAV files in temp directory TMP</dd> 
<dt><b>--notags</b></dt> 
<dd>Do not copy ID3 or OGG tags to the output file</dd>
</dl>
<p>The following four options may be used to set the encoder and decoder commands for mp3 and ogg vorbis. %m is expanded to the name of the mp3 or vorbis file, %w expands to the name of the temporary WAV file, and %b expands to the bitrate, as specified by the --bitrate option. Run <b>normalize-mp3</b> with no arguments to see the default values.</p>
<dl> 
<dt><b>--mp3encode=</b><i>X</i></dt> 
<dd>mp3 encoder</dd> 
<dt><b>--mp3decode=</b><i>X</i></dt> 
<dd>mp3 decoder</dd> 
<dt><b>--oggencode=</b><i>X</i></dt> 
<dd>ogg vorbis encoder</dd> 
<dt><b>--oggdecode=</b><i>X</i></dt> 
<dd>ogg vorbis decoder</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>These arguments are passed as arguments to normalize-audio.</b></dt> 
<dd>Run &quot;normalize-audio <b>--help</b>&quot; for more info.</dd> 
<dt><b>-a</b> AMP</dt> 
 
<dt><b>-g</b> ADJ</dt> 
 
<dt><b>-n</b></dt> 
 
<dt><b>-T</b> THR</dt> 
 
<dt><b>-b</b></dt> 
 
<dt><b>-m</b></dt> 
 
<dt><b>-v</b></dt> 
 
<dt><b>-q</b></dt> 

</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;chrisvaill@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p>The <b>normalize-audio(1)</b> Man page</p> <h2>NOTES</h2>
<p>This page was provided by Eduardo Maçan &lt;macan@debian.org&gt;</p>
