---

title: "pw-dot(1)"
name: "pw-dot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-dot/"
description: "pw-dot – The PipeWire dot graph dump"
---

<p>pw-dot – The PipeWire dot graph dump</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-dot [options]</code></pre><h2>DESCRIPTION</h2>
<p>Create a .dot file of the PipeWire graph.</p>

<p>The .dot file can then be visualized with a tool like <b>dotty</b> or rendered to a PNG file with dot -Tpng pw.dot -o pw.png.</p>
 <h2>OPTIONS</h2>
<p><b>-r | --remote=NAME</b></p>
<p>The name the remote instance to connect to. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-a | --all</b></p>
<p>Show all object types.</p>
<p><b>-s | --smart</b></p>
<p>Show linked objects only.</p>
<p><b>-d | --detail</b></p>
<p>Show all object properties.</p>
<p><b>-o FILE | --output=FILE</b></p>
<p>Output file name (Default pw.dot). Use - for stdout.</p>
<p><b>-L | --lr</b></p>
<p>Lay the graph from left to right, instead of dot's default top to bottom.</p>
<p><b>-9 | --90</b></p>
<p>Lay the graph using 90-degree angles in edges.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-mon/">pw-mon</a>(1)</b>,</p>
