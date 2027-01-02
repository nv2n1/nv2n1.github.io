---
title: "tetraproc(1)"
name: "tetraproc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tetraproc/"
description: "tetraproc – Tetrahedral Microphone Processor"
---

<p>tetraproc – Tetrahedral Microphone Processor</p> <h2>DESCRIPTION</h2>
<p><b>TetraProc</b> is a microphone processor, which converts the A-format signals from a tetrahedral Ambisonic microphone into B-format signals ready for recording.</p>
<p><b>TetraProc</b> consists of two parts: the A/B converter and the metering and monitoring. Tetrafile only has the A/B conversion part which is otherwise identical.</p>
<p>Both TetraProc and TetraFile will normally use the Furse-Malham form of B-format in which the W signal is attenuated by 3dB w.r.t. the first order ones. Both can also use the 'normalised' and 'semi- normalised' forms if required. For safety, this can be changed on the command line only, and Tetraproc will show the current setting in its metering window. Note that the coefficients shown in the config window are independent of this - they are _always_ in the semi-normalised form (i.e. they do not include the 3dB attenuation on W for Furse-Malham, nor the 4.8dB gain on XYZ for the normalised one).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this text</dd> 
<dt><b>-B</b></dt> 
<dd>Ambisonic mode</dd> 
<dt><b>-name</b> &lt;name&gt;</dt> 
<dd>JACK client name</dd> 
<dt><b>-s</b> &lt;server&gt;</dt> 
<dd>JACK server name</dd> 
<dt><b>-g</b> &lt;geometry&gt;</dt> 
<dd>Window position</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tetrafile</b>(1)</p> <h2>AUTHOR</h2>
<p>tetraproc was written by Fons Adriaensen &lt;fons@linuxaudio.org&gt;.</p>
<p>This manual page was written by Alessio Treglia &lt;alessio@debian.org&gt; for the Debian project (but may be used by others).</p>
