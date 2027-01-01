---
title: "limnoria-plugin-doc(1)"
name: "limnoria-plugin-doc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-limnoria-plugin-doc/"
description: "limnoria-plugin-doc – Generates the documentation for a Limnoria plugin"
---

<p>limnoria-plugin-doc – Generates the documentation for a Limnoria plugin</p> <h2>SYNOPSIS</h2>
<pre><code>limnoria-plugin-doc [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>limnoria-plugin-doc</b> is used to generate documentation (StructuredText or reStructuredText format) for a <i>limnoria</i>(1) plugin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Clean the various data/conf/log directories after generating the docs.</dd> 
<dt><b>-o</b>, <b>--output-dir=</b><i>OUTPUTDIR</i></dt> 
<dd>Specifies the directory in which to write the documentation for the plugin.</dd> 
<dt><b>-f</b>, <b>--format=</b><i>FORMAT</i></dt> 
<dd>Specifies which output format to use. Choices are 'rst' or 'stx'.</dd> 
<dt><b>--plugins-dir=</b><i>PLUGINSDIRS</i></dt> 
<dd>Looks in the given directory for plugins and generates documentation for all of them.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i>limnoria</i>(1), <i>limnoria-test</i>(1), <i>limnoria-botchk</i>(1), <i>limnoria-wizard</i>(1), <i>limnoria-adduser</i>(1), <i>limnoria-plugin-create</i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by James McCoy &lt;vega dot james at gmail dot com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the Limnoria license, a BSD-style license.</p>
