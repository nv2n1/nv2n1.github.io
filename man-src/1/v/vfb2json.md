---
title: "vfb2json(1)"
name: "vfb2json"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfb2json/"
description: "vfb2json – convert a FontLab Studio 5 VFB file to JSON"
---

<p>vfb2json – convert a FontLab Studio 5 VFB file to JSON</p> <h2>SYNOPSIS</h2>
<pre><code>vfb2json [options] inputpath</code></pre><h2>DESCRIPTION</h2>
<p><b>vfb2json</b> generates a JSON representation that closely adheres to the structure of a FontLab Studio 5 VFB file.</p>
<p>Unless the <b>-p</b> option is given, the output is written to <i>inputpath</i>.vfb.json in the same directory as the input file. Existing output files are overwritten.</p>
<p>This tool is expected to be mostly used for debugging purposes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>-d</b>, <b>--no-decompile</b></dt> 
<dd>Don't decompile data, output binary in JSON.</dd> 
<dt><b>--header</b></dt> 
<dd>Only read the VFB header, not the actual data.</dd> 
<dt><b>-m</b>, <b>--minimal</b></dt> 
<dd>Parse only a minimal amount of data.</dd> 
<dt><b>-p</b>, <b>--path</b> <b><i>PATH</i></b></dt> 
<dd>Output folder for the resulting JSON file.</dd> 
<dt><b>-r</b>, <b>--roundtrip</b></dt> 
<dd>Roundtrip data by decompiling and compiling again before saving.</dd> 
<dt><b>-u</b>, <b>--unicode-strings</b></dt> 
<dd>Force strings to be interpreted as Unicode instead of Windows-1252.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>inputpath</i></dt> 
<dd>Input file path (.vfb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vfb3ufo</b>(1), <b>vfb2tth</b>(1), <b>vfbcu2qu</b>(1), <b>vfbdiff</b>(1)</p>
