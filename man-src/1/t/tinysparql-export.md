---
title: "tinysparql-export(1)"
name: "tinysparql-export"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-export/"
description: "tinysparql-export – Export all data from a TinySPARQL database."
---

<p>tinysparql-export – Export all data from a TinySPARQL database.</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql export [options...] [IRI...]</code></pre><h2>DESCRIPTION</h2>
<p><b>tinysparql export</b> exports data stored in a TinySPARQL database, in Turtle format. By default all data is exported, if any <b>IRI</b>, only those resources will be printed.</p>
<p>The output is intended to be machine-readable, not human readable. Use a tool such as <a href="/docs/linux/man/1-rapper/">rapper</a>(1) to convert the data to different formats.</p> <h2>OPTIONS</h2>
<p><b>-o, --output-format=&lt;</b><b></b><i>RDF_FORMAT</i><b>&gt;</b></p>
<p>Choose which RDF format to use to output results. Supported formats are <i>turtle</i>, <i>trig</i> and <i>json-ld</i>.</p>
<p><b>-g, --show-graphs</b></p>
<p>Deprecated. Does the same than <b>--output-format trig</b>.</p>
<p><b>--2to3</b></p>
<p>Helper for migrating data from Tracker 2.x databases. This option takes an argument specifying the scope. Only the “files-starred” argument is available so far.</p>
<p><b>--keyfile</b></p>
<p>Outputs the data in a key file format. Only may be used with --2to3</p> <h2>EXAMPLES</h2>
<p>Export all data from Tracker Index and prettify the output using <a href="/docs/linux/man/1-rapper/">rapper</a>(1).::</p>
 <pre>$ tinysparql export -b org.freedesktop.Tracker3.Miner.Files | rapper - -I . -i turtle -o turtle</pre> <h2>SEE ALSO</h2>
<p><b>tinysparql-import</b>(1), <b>tinysparql-sparql</b>(1).</p>
