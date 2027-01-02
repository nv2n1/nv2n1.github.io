---
title: "ufo-prof(1)"
name: "ufo-prof"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufo-prof/"
description: "ufo-prof – Analyse profile output from UFO"
---

<p>ufo-prof – Analyse profile output from UFO</p> <h2>SYNOPSIS</h2>
<pre><code>ufo-prof [--trace | --opencl]</code></pre><h2>DESCRIPTION</h2>
<p>Evaluates the run-time and OpenCL profiling output from the UFO tools. If passed the files generated, it can determine the input type automatically. Otherwise, the <b>--trace</b> and <b>--opencl</b> flags have to be passed.</p> <h2>OPTIONS</h2>
<p><b>--trace</b></p>
<p>Denotes the input is run-time trace data.</p>
<p><b>--opencl</b></p>
<p>Denotes the input is OpenCL trace data.</p>
