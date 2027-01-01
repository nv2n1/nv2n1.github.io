---
title: "text2wave(1)"
name: "text2wave"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2wave/"
description: "text2wave – convert text to .wav files"
---

<p>text2wave – convert text to .wav files</p> <h2>SYNOPSIS</h2>
<pre><code>text2wave [options] &lt; text &gt; sound.wav</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of the festival text-to-speech system. It is a wrapper for festival's Scheme code for easy usage in TTS scripts.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-mode</b></dt> 
<dd><i>string</i> <br/> Explicit tts mode.</dd> 
<dt><b>-o</b></dt> 
<dd><i>ofile</i> <br/> File to save waveform to. <br/> The default is <b>stdout.</b></dd> 
<dt><b>-otype</b></dt> 
<dd><i>string</i> <br/> Output waveform type: alaw, ulaw, snd, aiff, riff, nist etc. <br/> The default is <b>riff.</b></dd> 
<dt><b>-f</b></dt> 
<dd><i>integer</i> <br/> Output frequency.</dd> 
<dt><b>-scale</b></dt> 
<dd><i>float</i> <br/> Volume factor.</dd> 
<dt><b>-eval</b></dt> 
<dd><i>string</i> <br/> File or lisp s-expression to be evaluated before synthesis.  </dd>
</dl> <h2>BUGS</h2>
<p>More than you can imagine.</p>
<p>A manual with much detail (though not complete) is available in distributed as part of the system and is also accessible at <br/> http://www.cstr.ed.ac.uk/projects/festival/manual/</p>
<p>Although we cannot guarantee the time required to fix bugs, we would appreciated it if they were reported to <br/> festival-bug@cstr.ed.ac.uk</p>
 <h2>AUTHOR</h2>
<p>Alan W Black, Richard Caley and Paul Taylor <br/> (C) Centre for Speech Technology Research, 1996-1998 <br/> University of Edinburgh <br/> 80 South Bridge <br/> Edinburgh EH1 1HN <br/> http://www.cstr.ed.ac.uk/projects/festival.html</p>
