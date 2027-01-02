---
title: "aubio(1)"
name: "aubio"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aubio/"
description: "aubio – a command line tool to extract information from sound files"
---

<p><b>aubio </b>- a command line tool to extract information from sound files <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>aubio [-h] [-V] &lt;command&gt; ...</code></pre><h2>COMMANDS</h2>
<p>The general syntax is &quot;<b>aubio</b> &lt;command&gt; &lt;soundfile&gt; [options]&quot;. The following commands are available:</p>
<dl> 
<dt><b>onset</b></dt> 
<dd>get onset times</dd> 
<dt><b>pitch</b></dt> 
<dd>extract fundamental frequency</dd> 
<dt><b>beat</b></dt> 
<dd>get locations of beats</dd> 
<dt><b>tempo</b></dt> 
<dd>get overall tempo in bpm</dd> 
<dt><b>notes</b></dt> 
<dd>get midi-like notes</dd> 
<dt><b>mfcc</b></dt> 
<dd>extract mel-frequency cepstrum coefficients</dd> 
<dt><b>melbands</b></dt> 
<dd>extract mel-frequency energies per band</dd>
</dl>
<p>For a list of available commands, use &quot;<b>aubio</b> <b>-h</b>&quot;. For more info about each command, use &quot;<b>aubio</b> &lt;command&gt; <b>--help</b>&quot;.</p> <h2>GENERAL OPTIONS</h2>
<p>These options can be used before any command has been specified.</p>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show help message and exit</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>show version</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>The following options can be used with all commands:</p>
<dl> 
<dt><b>&lt;source_uri&gt;, <b>-i</b> &lt;source_uri&gt;, <b>--input</b> &lt;source_uri&gt;</b></dt> 
<dd>input sound file to analyse (required)</dd> 
<dt><b><b>-r</b> &lt;freq&gt;, <b>--samplerate</b> &lt;freq&gt;</b></dt> 
<dd>samplerate at which the file should be represented (default: 0, e.g. samplerate of the input sound)</dd> 
<dt><b><b>-H</b> &lt;size&gt;, <b>--hopsize</b> &lt;size&gt;</b></dt> 
<dd>overlap size, number of samples between two consecutive analysis (default: 256)</dd> 
<dt><b><b>-B</b> &lt;size&gt;, <b>--bufsize</b> &lt;size&gt;</b></dt> 
<dd>buffer size, number of samples used for each analysis, (e.g. FFT length, default: 512)</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show help message and exit</dd> 
<dt><b><b>-T</b> format, <b>--time-format</b> format</b></dt> 
<dd>select time values output format (samples, ms, seconds) (default: seconds)</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>be verbose (increment verbosity by 1, default: 1)</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>be quiet (set verbosity to 0)</dd>
</dl> <h2>ONSET</h2>
<p>The following additional options can be used with the &quot;onset&quot; subcommand.</p>
<dl> 
<dt><b><b>-m</b> &lt;method&gt;, <b>--method</b> &lt;method&gt;</b></dt> 
<dd>onset novelty function &lt;default|energy|hfc|complex|phase|specdiff|kl|mkl|specflux&gt; (default: default)</dd> 
<dt><b><b>-t</b> &lt;threshold&gt;, <b>--threshold</b> &lt;threshold&gt;</b></dt> 
<dd>threshold (default: unset)</dd> 
<dt><b><b>-s</b> &lt;value&gt;, <b>--silence</b> &lt;value&gt;</b></dt> 
<dd>silence threshold, in dB (default: <b>-70</b>)</dd> 
<dt><b><b>-M</b> &lt;value&gt;, <b>--minioi</b> &lt;value&gt;</b></dt> 
<dd>minimum Inter-Onset Interval (default: 12ms)</dd>
</dl> <h2>PITCH</h2>
<p>The following additional options can be used with the &quot;pitch&quot; subcommand.</p>
<dl> 
<dt><b><b>-m</b> &lt;method&gt;, <b>--method</b> &lt;method&gt;</b></dt> 
<dd>pitch detection method &lt;default|yinfft|yin|mcomb|fcomb|schmitt&gt; (default: default, e.g. yinfft)</dd> 
<dt><b><b>-t</b> &lt;threshold&gt;, <b>--threshold</b> &lt;threshold&gt;</b></dt> 
<dd>tolerance (default: unset)</dd> 
<dt><b><b>-s</b> &lt;value&gt;, <b>--silence</b> &lt;value&gt;</b></dt> 
<dd>silence threshold, in dB (default: <b>-70</b>)</dd>
</dl>
<p>The default buffer size for the beat algorithm is 2048. The default hop size is 256.</p> <h2>BEAT</h2>
<p>The &quot;beat&quot; command accepts all common options and no additional options.</p>
<p>The default buffer size for the beat algorithm is 1024. The default hop size is 512.</p> <h2>TEMPO</h2>
<p>The &quot;tempo&quot; command accepts all common options and no additional options.</p>
<p>The default buffer size for the beat algorithm is 1024. The default hop size is 512.</p> <h2>NOTES</h2>
<p>The following additional options can be used with the &quot;notes&quot; subcommand.</p>
<dl> 
<dt><b><b>-s</b> &lt;value&gt;, <b>--silence</b> &lt;value&gt;</b></dt> 
<dd>silence threshold, in dB (default: <b>-70</b>)</dd> 
<dt><b><b>-d</b> &lt;value&gt;, <b>--release-drop</b> &lt;value&gt;</b></dt> 
<dd>release drop level, in dB. If the level drops more than this amount since the last note started, the note will be turned off (default: 10).</dd>
</dl> <h2>MFCC</h2>
<p>The &quot;mfcc&quot; command accepts all common options and no additional options.</p> <h2>MELBANDS</h2>
<p>The &quot;melbands&quot; command accepts all common options and no additional options.</p> <h2>EXAMPLES</h2>
<p>Extract onsets using a minimum inter-onset interval of 30ms:</p>

<pre>    aubio onset /path/to/input_file -M 30ms
</pre><p>Extract pitch with method &quot;mcomb&quot; and a silence threshold of <b>-90dB</b>:</p>
<pre>    aubio pitch /path/to/input_file -m mcomb -s -90.0
</pre><p>Extract MFCC using the standard Slaney implementation:</p>
<pre>    aubio mfcc /path/to/input_file -r 44100
</pre> <h2>SEE ALSO</h2>
<p><b>aubiocut</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Paul Brossier &lt;piem@aubio.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
