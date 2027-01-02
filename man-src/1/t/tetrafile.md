---
title: "tetrafile(1)"
name: "tetrafile"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tetrafile/"
description: "tetrafile – Tetrahedral Microphone Processor"
---

<p>tetrafile – Tetrahedral Microphone Processor</p> <h2>SYNOPSIS</h2>
<pre><code>tetrafile &lt;options&gt; &lt;config file&gt; &lt;input file(s)&gt; &lt;output file&gt;</code></pre><h2>TetraProc</h2>
<p>is a microphone processor, which converts the A-format signals from a tetrahedral Ambisonic microphone into B-format signals ready for recording. <b>TetraProc</b> consists of two parts: the A/B converter and the metering and monitoring. <b>Tetrafile</b> only has the A/B conversion part which is otherwise identical.</p>
<p>When using tetrafile, make sure to include the high pass filter option with a reasonable cutoff frequency - without it some mics (in particular Core Sound's) are very sensitive to LF noise.</p>
<p>The default output file type for Tetrafile is '.amb', which is a WAVEX file with a special GUID identifying it as Ambisonic. Not all tools can read this, use either .caf or .wav in those cases. Note that the file type is set using the command line options and does not depend on the filename extension.</p> <h2>OPTIONS</h2>
<p>The default options are <b>--fuma</b>, <b>--amb</b>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this text.</dd> 
<dt><b>--stin</b></dt> 
<dd>Stereo input files.</dd> 
<dt><b>--hpf</b> &lt;frequency&gt;</dt> 
<dd>Highpass filter.</dd> 
<dt><b>--fuma</b>, <b>--sn3d</b>, <b>--n3d</b></dt> 
<dd>B format standard.</dd> 
<dt><b>--invx</b>, <b>--invy</b>, <b>--invz</b></dt> 
<dd>B format inversion.</dd> 
<dt><b>--endf</b></dt> 
<dd>Endfire mode.</dd> 
<dt><b>--amb</b>, <b>--caf</b>, <b>--wav</b></dt> 
<dd>Output file type.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tetraproc</b>(1)</p> <h2>AUTHOR</h2>
<p>tetrafile was written by Fons Adriaensen &lt;fons@linuxaudio.org&gt;.</p>
<p>This manual page was written by Alessio Treglia &lt;alessio@debian.org&gt; for the Debian project (but may be used by others).</p>
