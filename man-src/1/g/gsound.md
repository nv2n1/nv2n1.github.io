---
title: "gsound(1)"
name: "gsound"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsound/"
description: "gsound – Tool for doing sound I/O using the sound gensio"
---

<p>gsound – Tool for doing sound I/O using the sound gensio</p>
 <h2>SYNOPSIS</h2>
<pre><code>gsound [-r|--rate num] [-n|--nbufs num] [-c|--channels num] [-s|--bufsize num] [-t|--type num] [-f|--format str] [-p|--play] [-L|--list-devs] [-d|--debug] [-h|--help] &lt;device&gt; [&lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gsound</b> program allows you to record/play sound to/from the given sound device. Sound data goes to/from file, or stdio if the file isn't given.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-r|--rate num</i></dt> 
<dd>The sample rate, defaults to 44100.</dd> 
<dt><i>-n|--nbufs num</i></dt> 
<dd>The number of buffers, defaults to 4.</dd> 
<dt><i>-c|--channels num</i></dt> 
<dd>The number of channels, defaults to 1.</dd> 
<dt><i>-s|--bufsize num</i></dt> 
<dd>The number of buffer size, defaults to 2048.</dd> 
<dt><i>-t|--type num</i></dt> 
<dd>The interface type, either alsa (Linux), win (Windows), portaudio (generally MacOS) or file. Default to alsa, win, or portaudio depending on the platform.</dd> 
<dt><i>-f|--format str</i></dt> 
<dd>The I/O format. Default to float. May be one of double, float, int32, int24, int16, or int8</dd> 
<dt><i>-p|--play</i></dt> 
<dd>Playback data from stdin. The default is to record data to stdout.</dd> 
<dt><i>-L|--list-devs</i></dt> 
<dd>List available devices and exit.</dd> 
<dt><i>-d|--debug</i></dt> 
<dd>Enable debug. Specify more than once to increase the debug level</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gensio(5)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
