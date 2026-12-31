---
title: "afwriteframes(3)"
name: "afwriteframes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afwriteframes/"
description: "afWriteFrames – write sample frames to a track in an audio file"
---

<p>afWriteFrames – write sample frames to a track in an audio file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AFframecount afWriteFrames(AFfilehandle file, int track, const void *data,
    AFframecount count);</code></pre><h2>DESCRIPTION</h2>
<p>afWriteFrames attempts to write up to <i>count</i> frames of audio data from the buffer <i>data</i> to the audio file handle <i>file</i>.</p> <h2>PARAMETERS</h2>
<p><i>file</i> is a valid file handle returned by <b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3).</p>
<p><i>track</i> is always AF_DEFAULT_TRACK for all currently supported file formats.</p>
<p><i>data</i> is a buffer of sample frames to be written to the file.</p>
<p><i>count</i> is the number of sample frames to be written.</p> <h2>RETURN VALUE</h2>
<p>afWriteFrames returns the number of sample frames successfully written to <i>file</i>.</p> <h2>ERRORS</h2>
<p>afWriteFrames can produce these errors:</p>
<p>AF_BAD_FILEHANDLE</p>
<p>the file handle was invalid</p>
<p>AF_BAD_TRACKID</p>
<p>the track is not AF_DEFAULT_TRACK</p>
<p>AF_BAD_WRITE</p>
<p>writing audio data to the file failed</p>
<p>AF_BAD_LSEEK</p>
<p>seeking within the file failed</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afreadframes/">afReadFrames</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
