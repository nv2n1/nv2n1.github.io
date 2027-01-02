---
title: "avibox(1)"
name: "avibox"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avibox/"
description: "avibox – merge multimedia files into an AVI file"
---

<p>avibox – merge multimedia files into an AVI file</p> <h2>SYNOPSIS</h2>
<pre><code>avibox [global options] -o &lt;output&gt; -i &lt;input&gt; [local options] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>avibox</b> takes the input from several media files and joins their streams (all of them or just a selection) into an AVI file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage and quit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity level.</dd> 
<dt><b>-f, --fourcc fourcc</b></dt> 
<dd>Forces the FourCC to the specified value.</dd> 
<dt><b>-o, --output </b><i>output</i></dt> 
<dd>Specifies the name of the output file.</dd> 
<dt><b>-s, --split </b><i>size</i></dt> 
<dd>Splits the output file after a given size.</dd> 
<dt><b>-i, --input </b><i>input</i></dt> 
<dd>Specifies the input AVI file.</dd> 
<dt><b>-n, --noaudio</b></dt> 
<dd>Removes all audio streams from the input file</dd>
</dl> <h2>FILE TYPES</h2>
<dl> 
<dt>AVI as the video and audio source (only MP3 and AC3 audio tracks at the moment)</dt> 
 
<dt>AC3 audio files</dt> 
 
<dt>MP3 audio files</dt> 

</dl> <h2>AUTHORS</h2>
<p>Manual page by Olivier Rolland</p>
