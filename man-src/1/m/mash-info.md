---
title: "mash-info(1)"
name: "mash-info"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash-info/"
description: "mash-info – display information about sketch files"
---

<p>mash-info – display information about sketch files</p> <h2>SYNOPSIS</h2>
<pre><code>mash info [options] &lt;sketch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Displays information about sketch files.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Help</p>
<p><b>-H</b></p>
<p>Only show header info. Do not list each sketch. Incompatible with <b>-t</b> and <b>-c</b>.</p>
<p><b>-t</b></p>
<p>Tabular output (rather than padded), with no header. Incompatible with <b>-H</b> and <b>-c</b>.</p>
<p><b>-c</b></p>
<p>Show hash count histograms for each sketch. Incompatible with <b>-H</b> and <b>-t</b>.</p>
<p><b>-d</b></p>
<p>Dump sketches in JSON format. Incompatible with <b>-H</b>, <b>-t</b>, and <b>-c</b>.</p> <h2>SEE ALSO</h2>
<p>mash(1)</p>
