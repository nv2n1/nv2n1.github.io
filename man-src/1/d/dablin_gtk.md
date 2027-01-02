---
title: "dablin_gtk(1)"
name: "dablin_gtk"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dablin_gtk/"
description: "dablin_gtk – GTK DAB/DAB+ receiver for Linux"
---

<p>dablin_gtk – GTK DAB/DAB+ receiver for Linux</p> <h2>SYNOPSIS</h2>
<pre><code>dablin_gtk (options) [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>DABlin</b> plays a DAB/DAB+ audio service – from a live transmission or from a stored ensemble recording (ETI-NI, or EDI AF with ETI). Both DAB (MP2) and DAB+ (AAC-LC, HE-AAC, HE-AAC v2) services are supported.</p>
<p>The GTK GUI version in addition supports the data applications Dynamic Label and MOT Slideshow (if used by the selected service).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Source format: &quot;eti&quot; (default), &quot;edi&quot;</dd> 
<dt><b>-d &lt;binary&gt;</b></dt> 
<dd>Use DAB live source (using the mentioned binary)</dd> 
<dt><b>-D &lt;type&gt;</b></dt> 
<dd>DAB live source type: &quot;dab2eti&quot; (default), &quot;eti-cmdline&quot;</dd> 
<dt><b>-C &lt;ch&gt;,...</b></dt> 
<dd>Channels to be listed (comma separated; requires DAB live source; an optional gain can also be specified, e.g. &quot;5C:-54&quot;)</dd> 
<dt><b>-c &lt;ch&gt;</b></dt> 
<dd>Channel to be played (requires DAB live source)</dd> 
<dt><b>-l &lt;label&gt;</b></dt> 
<dd>Label of the service to be played</dd> 
<dt><b>-1</b></dt> 
<dd>Play the first service found</dd> 
<dt><b>-s &lt;sid&gt;</b></dt> 
<dd>ID of the service to be played</dd> 
<dt><b>-x &lt;scids&gt;</b></dt> 
<dd>ID of the service component to be played (requires service ID)</dd> 
<dt><b>-g &lt;gain&gt;</b></dt> 
<dd>USB stick gain to pass to DAB live source (auto gain is default)</dd> 
<dt><b>-G</b></dt> 
<dd>Use default gain for DAB live source (instead of auto gain)</dd> 
<dt><b>-r &lt;path&gt;</b></dt> 
<dd>Path for recordings (default: /tmp)</dd> 
<dt><b>-P &lt;size&gt;</b></dt> 
<dd>Recording prebuffer size in seconds (default: 0)</dd> 
<dt><b>-p</b></dt> 
<dd>Output raw PCM to stdout instead of using SDL</dd> 
<dt><b>-w</b></dt> 
<dd>Output RIFF WAVE with PCM to stdout instead of using SDL (useful only on Little Endian)</dd> 
<dt><b>-u</b></dt> 
<dd>Output untouched audio stream to stdout instead of using SDL</dd> 
<dt><b>-I</b></dt> 
<dd>Don't catch up on stream after interruption</dd> 
<dt><b>-Y</b></dt> 
<dd>Initially disable Dynamic Label Plus (DL+)</dd> 
<dt><b>-S</b></dt> 
<dd>Initially disable slideshow</dd> 
<dt><b>-L</b></dt> 
<dd>Enable loose behaviour (e.g. PAD conformance)</dd> 
<dt><b>-F</b></dt> 
<dd>Disable dynamic FIC messages (dynamic PTY, announcements)</dd> 
<dt><b>file</b></dt> 
<dd>Input file to be played (stdin, if not specified)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dablin</b>(1)</p>
