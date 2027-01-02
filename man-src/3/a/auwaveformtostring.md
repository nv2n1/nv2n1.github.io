---
title: "AuWaveFormToString(3)"
name: "auwaveformtostring"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auwaveformtostring/"
description: "AuWaveFormToString"
---

<h2><b>Name</b></h2>
<p><b>AuWaveFormToString</b> - return string description of wave form.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
char *AuWaveFormToString(waveform)
unsigned int waveform;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>waveform</i></dt> 
<dd>Specifies the waveform. Currently the following waveforms are defined: <b>AuWaveFormSquare</b>, <b>AuWaveFormSine</b>, <b>AuWaveFormSaw</b>, <b>AuWaveFormConstant</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuWaveFormToString</b> returns a string description of <i>waveform</i> or &quot;unknown&quot; if it isnt recognized.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuStringToWaveForm</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
