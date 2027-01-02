---
title: "gnuradio-companion(1)"
name: "gnuradio-companion"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnuradio-companion/"
description: "gnuradio-companion – GNU Radio Companion (GRC) is a graphical tool for creating GNU Radio signal flowgraphs."
---

<p>gnuradio-companion – GNU Radio Companion (GRC) is a graphical tool for creating GNU Radio signal flowgraphs.</p> <h2>SYNOPSIS</h2>
<pre><code>gnuradio-companion [options] [flowgraphs]</code></pre><h2>DESCRIPTION</h2>
<p>GNU Radio is a free &amp; open-source software development toolkit that provides signal processing blocks to implement software-defined radios and signal-processing systems. The GNU Radio applications themselves are generally known as &quot;flowgraphs&quot;, which are a series of signal processing blocks connected together, thus describing a data flow.</p>
<p><b>gnuradio-companion</b> is effectively a Python code-generation tool. When a flowgraph is &quot;compiled&quot; in GRC, it generates Python code that creates the desired GUI windows and widgets, and creates and connects the blocks in the flowgraph.</p> <h2>OPTIONS</h2>
<p><i>flowgraphs</i> Invoke the program with one or more existing flowgraphs.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a help message and exit.</dd> 
<dt><b>--log</b></dt> 
<dd>defines the level of logging output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://wiki.gnuradio.org/index.php/GNURadioCompanion</p>
