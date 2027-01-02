---
title: "esmerge(1)"
name: "esmerge"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esmerge/"
description: "esmerge – Merge the contents of two ES to make a TS"
---

<p><code>esmerge</code> – Merge the contents of two ES to make a TS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>esmerge</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-x</code>] [<code>-h264</code> | <code>-avs</code>] [<code>-vidrate</code> <var>video_hz</var>] [<code>-rate</code> <var>audio_hz</var> | <code>-cd</code> | <code>-dat</code>] [<code>-adts</code> | <code>-l2</code> | <code>-mp2adts</code> | <code>-mp4adts</code> | <code>-ac3</code>] [<code>-patpmtfreq</code> <var>pat_freq</var>] <var>video_file audio_file out_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Merge the contents of two Elementary Stream (ES) files, one containing video data, and the other audio, to produce an output file containing Transport Stream (TS).</p> <h3>Files</h3>
<dl> 
<dt><var>video_file</var></dt> 
<dd>is the ES file containing video.</dd> 
<dt><var>audio_file</var></dt> 
<dd>is the ES file containing audio.</dd> 
<dt><var>out_file</var></dt> 
<dd>is the resultant TS file.</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about each audio/video frame</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-x</code></dt> 
<dd>Output diagnostic information.</dd> 
<dt><code>-h264</code></dt> 
<dd>The video stream is H.264 (the default)</dd> 
<dt><code>-avs</code></dt> 
<dd>The video stream is AVS</dd> 
<dt><code>-vidrate</code> <var>video_hz</var></dt> 
<dd>Video frame rate in Hz - defaults to 25Hz.</dd> 
<dt><code>-rate</code> <var>audio_hz</var></dt> 
<dd>Audio sample rate in Hertz - defaults to 44100, i.e., 44.1KHz.</dd> 
<dt><code>-cd</code></dt> 
<dd>Equivalent to <code>-rate</code> <code>44100</code> (CD rate), the default.</dd> 
<dt><code>-dat</code></dt> 
<dd>Equivalent to <code>-rate</code> <code>48000</code> (DAT rate).</dd> 
<dt><code>-adts</code></dt> 
<dd>The audio stream is ADTS (the default)</dd> 
<dt><code>-l2</code></dt> 
<dd>The audio stream is MPEG layer 2 audio</dd> 
<dt><code>-mp2adts</code></dt> 
<dd>The audio stream is MPEG-2 style ADTS regardless of ID bit</dd> 
<dt><code>-mp4adts</code></dt> 
<dd>The audio stream is MPEG-4 style ADTS regardless of ID bit</dd> 
<dt><code>-ac3</code></dt> 
<dd>The audio stream is Dolby AC-3 in ATSC</dd> 
<dt><code>-patpmtfreq</code> <var>pat_freq</var></dt> 
<dd>PAT and PMT will be inserted every <var>pat_freq</var> video frames. By default, <var>pat_freq</var> = 0 and PAT/PMT are inserted only at the start of the output stream.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p> <h2>BUGS</h2>
<p>For the moment, the video input must be H.264 or AVS, and the audio input ADTS, AC-3 ATSC or MPEG layer 2. Also, the audio is assumed to have a constant number of samples per frame.</p>
