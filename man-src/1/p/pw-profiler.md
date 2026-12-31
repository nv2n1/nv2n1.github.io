---

title: "pw-profiler(1)"
name: "pw-profiler"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-profiler/"
description: "pw-profiler – The PipeWire profiler"
---

<p>pw-profiler – The PipeWire profiler</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-profiler [options]</code></pre><h2>DESCRIPTION</h2>
<p>Start profiling a PipeWire instance.</p>

<p>If the server has the profiler module loaded, this program will connect to it and log the profiler data. Profiler data contains times and durations when processing nodes and devices started and completed.</p>

<p>When this program is stopped, a set of <b>gnuplot</b> files and a script to generate SVG files from the .plot files is generated, along with a .html file to visualize the profiling results in a browser.</p>

<p>This function uses the same data used by <i>pw-top</i>.</p>
 <h2>OPTIONS</h2>
<p><b>-r | --remote=NAME</b></p>
<p>The name the remote instance to monitor. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-o | --output=FILE</b></p>
<p>Profiler output name (default &quot;profiler.log&quot;).</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b>pw-top(1)</b></p>
