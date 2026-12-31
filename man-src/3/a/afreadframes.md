---
title: "afreadframes(3)"
name: "afreadframes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afreadframes/"
description: "afReadFrames – read sample frames from a track in an audio file"
---

<p>afReadFrames – read sample frames from a track in an audio file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AFframecount afReadFrames(AFfilehandle file, int track, void *data,
    int count);</code></pre><h2>DESCRIPTION</h2>
<p>afReadFrames attempts to read up to <i>count</i> frames of audio data from the audio file handle <i>file</i> into the buffer at <i>data</i>.</p> <h2>PARAMETERS</h2>
<p><i>file</i> is a valid file handle returned by <b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3).</p>
<p><i>track</i> is always AF_DEFAULT_TRACK for all currently supported file formats.</p>
<p><i>data</i> is a buffer of storing <i>count</i> frames of audio sample data.</p>
<p><i>count</i> is the number of sample frames to be read.</p> <h2>RETURN VALUE</h2>
<p>afReadFrames returns the number of frames successfully read from <i>file</i>.</p> <h2>ERRORS</h2>
<p>afReadFrames can produce these errors:</p>
<p>AF_BAD_FILEHANDLE</p>
<p>the file handle was invalid</p>
<p>AF_BAD_TRACKID</p>
<p>the track parameter is not AF_DEFAULT_TRACK</p>
<p>AF_BAD_READ</p>
<p>reading audio data from the file failed</p>
<p>AF_BAD_LSEEK</p>
<p>seeking within the file failed</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afwriteframes/">afWriteFrames</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
