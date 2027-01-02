---
title: "ufo-launch(1)"
name: "ufo-launch"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufo-launch/"
description: "ufo-launch – Run UFO workflows"
---

<p>ufo-launch – Run UFO workflows</p> <h2>SYNOPSIS</h2>
<pre><code>ufo-launch [-t] [-a] [-d] [-q | --quieter] [--version]
           &lt;task1&gt; [KEY=VALUE] ! &lt;task2&gt; ! ...</code></pre><h2>DESCRIPTION</h2>
<p>Runs the workflow as specified on the command line. Plugins are specified one by one and separated by exclamation marks. Further parameterization is possible by specifying key-value assignments before finishing with an exclamation marks.</p>
<p>To push data from multiple streams enclose input streams in brackets.</p> <h2>OPTIONS</h2>
<p><b>--trace</b>, <b>-t</b></p>
<p>Output execution profiles that can be analysed with ufo-prof.</p>
<p><b>--address</b>, <b>-a</b></p>
<p>Host address of one or more ufod instances.</p>
<p><b>-q</b></p>
<p>Disable output of &quot;[n] items processed ...&quot;.</p>
<p><b>--quieter</b></p>
<p>Disable all output.</p>
<p><b>--version</b></p>
<p>Output version number.</p> <h2>EXAMPLES</h2>
<p>•Convert TIFF to HDF5:</p> <pre>$ ufo-launch read path=input*.tif ! write filename=output.h5:/foo</pre> 
<p>•Do flat-field-correction:</p> <pre>$ ufo-launch [read path=radios, read path=darks, read path=flats] ! \
             flat-field-correct ! null</pre>
