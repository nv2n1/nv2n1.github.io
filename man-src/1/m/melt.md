---
title: "melt(1)"
name: "melt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-melt/"
description: "melt – author, play, and encode multitrack audio/video compositions"
---

<p>melt – author, play, and encode multitrack audio/video compositions</p> <h2>SYNOPSIS</h2>
<pre><code>melt [options] [producer [name=value]* ]+</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-attach</b> filter[:arg] [name=value]*</dt> 
<dd>Attach a filter to the output</dd> 
<dt><b>-attach-cut</b> filter[:arg] [name=value]*</dt> 
<dd>Attach a filter to a cut</dd>
</dl>
<p><b>-attach-track</b> filter[:arg] [name=value]* Attach a filter to a track</p>
<dl> 
<dt><b>-attach-clip</b> filter[:arg] [name=value]*</dt> 
<dd>Attach a filter to a producer</dd> 
<dt><b>-audio-track</b> | <b>-hide-video</b></dt> 
<dd>Add an audio-only track</dd> 
<dt><b>-blank</b> frames</dt> 
<dd>Add blank silence to a track</dd> 
<dt><b>-chain</b> id[:arg] [name=value]*</dt> 
<dd>Add a producer as a chain</dd> 
<dt><b>-consumer</b> id[:arg] [name=value]*</dt> 
<dd>Set the consumer (sink)</dd> 
<dt><b>-debug</b></dt> 
<dd>Set the logging level to debug</dd> 
<dt><b>-filter</b> filter[:arg] [name=value]*</dt> 
<dd>Add a filter to the current track</dd> 
<dt><b>-getc</b></dt> 
<dd>Get keyboard input using getc</dd> 
<dt><b>-group</b> [name=value]*</dt> 
<dd>Apply properties repeatedly</dd> 
<dt><b>-help</b></dt> 
<dd>Show this message</dd> 
<dt><b>-jack</b></dt> 
<dd>Enable JACK transport synchronization</dd> 
<dt><b>-join</b> clips</dt> 
<dd>Join multiple clips into one cut</dd> 
<dt><b>-link</b> id[:arg] [name=value]*</dt> 
<dd>Add a link to a chain</dd> 
<dt><b>-loglevel</b> level</dt> 
<dd>Set the logging level (least to most): <br/> quiet panic, fatal, error, warning, info, verbose, debug, timings</dd> 
<dt><b>-mix</b> length</dt> 
<dd>Add a mix between the last two cuts</dd> 
<dt><b>-mixer</b> transition</dt> 
<dd>Add a transition to the mix</dd> 
<dt><b>-null-track</b> | <b>-hide-track</b></dt> 
<dd>Add a hidden track</dd> 
<dt><b>-profile</b> name</dt> 
<dd>Set the processing settings</dd> 
<dt><b>-progress</b></dt> 
<dd>Display progress along with position</dd> 
<dt><b>-progress2</b></dt> 
<dd>Display progress along with position on a new line</dd> 
<dt><b>-query</b></dt> 
<dd>List all of the registered services</dd> 
<dt><b>-query</b> &quot;consumers&quot; | &quot;consumer&quot;=id</dt> 
<dd>List consumers or show info about one</dd> 
<dt><b>-query</b> &quot;filters&quot; | &quot;filter&quot;=id</dt> 
<dd>List filters or show info about one</dd> 
<dt><b>-query</b> &quot;links&quot; | &quot;link&quot;=id</dt> 
<dd>List links or show info about one</dd> 
<dt><b>-query</b> &quot;producers&quot; | &quot;producer&quot;=id</dt> 
<dd>List producers or show info about one</dd> 
<dt><b>-query</b> &quot;transitions&quot; | &quot;transition&quot;=id</dt> 
<dd>List transitions, show info about one</dd> 
<dt><b>-query</b> &quot;profiles&quot; | &quot;profile&quot;=id</dt> 
<dd>List profiles, show info about one</dd> 
<dt><b>-query</b> &quot;presets&quot; | &quot;preset&quot;=id</dt> 
<dd>List presets, show info about one</dd> 
<dt><b>-query</b> &quot;formats&quot;</dt> 
<dd>List audio/video formats</dd> 
<dt><b>-query</b> &quot;audio_codecs&quot;</dt> 
<dd>List audio codecs</dd> 
<dt><b>-query</b> &quot;video_codecs&quot;</dt> 
<dd>List video codecs</dd> 
<dt><b>-quiet</b></dt> 
<dd>Set the logging level to quiet</dd> 
<dt><b>-remove</b></dt> 
<dd>Remove the most recent cut</dd> 
<dt><b>-repeat</b> times</dt> 
<dd>Repeat the last cut</dd> 
<dt><b>-repository</b> path</dt> 
<dd>Set the directory of MLT modules</dd> 
<dt><b>-serialise</b> [filename]</dt> 
<dd>Write the commands to a text file</dd> 
<dt><b>-setlocale</b></dt> 
<dd>Make numeric strings locale-sensitive (legacy support)</dd> 
<dt><b>-silent</b></dt> 
<dd>Do not display position/transport</dd> 
<dt><b>-split</b> relative-frame</dt> 
<dd>Split the last cut into two cuts</dd> 
<dt><b>-swap</b></dt> 
<dd>Rearrange the last two cuts</dd> 
<dt><b>-track</b></dt> 
<dd>Add a track</dd> 
<dt><b>-transition</b> id[:arg] [name=value]*</dt> 
<dd>Add a transition</dd> 
<dt><b>-verbose</b></dt> 
<dd>Set the logging level to verbose</dd> 
<dt><b>-timings</b></dt> 
<dd>Set the logging level to timings</dd> 
<dt><b>-version</b></dt> 
<dd>Show the version and copyright</dd> 
<dt><b>-video-track</b> | <b>-hide-audio</b></dt> 
<dd>Add a video-only track</dd>
</dl>
<p>For more help: &lt;https://www.mltframework.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Meltytech, LLC &lt;https://www.mltframework.org/&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
