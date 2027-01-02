---
title: "vamps(1)"
name: "vamps"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vamps/"
description: "vamps – Tool to recompress and modify the structure of a DVD"
---

<p>vamps – Tool to recompress and modify the structure of a DVD</p> <h2>SYNOPSIS</h2>
<pre><code>vamps [--evaporate|-e factor] [--ps-evaporate|-E factor] [--audio|-a a-streama-stream...] [--subpictures|-s s-stream,s-stream,...] [--verbose|-v] [--inject|-i injections-file] [--preserve|-p] [--ps-size|-S input-bytes] &lt;input&gt;output ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Vamps</b> was written to make cheap backups of DVDs under Linux.</p>
<p><b>Vamps</b> builds a wrapper around the requantizer to extract the elementary MPEG2 video stream from the DVD's program stream, feed it through the requantizer and finally re-pack it into the program stream again. Besides this, <b>Vamps</b> allows one to select audio and subtitle streams that should be copied into the output stream. This gives another small gain of disk space, since unwanted streams may be discarded.</p>
<p>Vamps is only a very basic, but nevertheless essential tool to transcode DVD videos to a smaller size. Vamps does not need to write temporary data files, which is a major advantage. Vamps is very fast. The downside is, that Vamps is not capable of making DVD backups on its own.</p>

 <h2>OPTIONS</h2>
<p>For options that require an argument, each duplication will override the previous argument value.</p>
<dl> 
<dt><b>--evaporate, -e </b><i>factor</i></dt> 
<dd>factor by which the embedded elementary video stream will approximately be shrunk (&gt;=1.0)</dd> 
<dt><b>--ps-evaporate, -E </b><i>factor</i></dt> 
<dd>factor by which the whole program stream will approximately be shrunk (&gt;=1.0) -e and -E are mutually exclusive.</dd> 
<dt><b>--audio, -a </b><i>a-streama-stream...</i></dt> 
<dd>select audio streams to keep. First stream is 1.</dd> 
<dt><b>--subpictures, -s </b><i>s-streams-stream...</i></dt> 
<dd>select subtitle streams to keep. First stream is 1.</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Increase verbosity level by one.</dd> 
<dt><b>--inject, -i </b><i>injections-file</i></dt> 
<dd>Load internal variable settings from file to seamlessly continue previous run. Write internal variables to file at program termination. If file does not exist, it is created. Useful to shrink several parts (chapters, titles) to a single target DVD.</dd> 
<dt><b>--preserve, -p</b></dt> 
<dd>Preserve numbering of audio and subtitle streams. If called without this option, Vamps renumbers the streams to ascending numbers starting with 1. This option disables renumbering so the original stream numbers are kept.</dd> 
<dt><b>--ps-size, -S </b><i>input-bytes</i></dt> 
<dd>If the input for Vamps does not come from a file (e.g. a pipe), the size of the full input program stream *MUST* be supplied in the command line. Size is in bytes.  </dd>
</dl> <h2>AUTHORS</h2>
<p>This manual page was written by Claudio Moratti &lt;maxer@knio.it&gt; for the <b>Debian</b> system (but may be used by others). It was slightly modified by Rogerio Brito &lt;rbrito@ime.usp.br&gt;. This document is released under the terms of the GNU General Public License, Version 2 and later.</p>
