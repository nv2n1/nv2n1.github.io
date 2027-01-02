---
title: "vfb2tth(1)"
name: "vfb2tth"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfb2tth/"
description: "vfb2tth – export TrueType hinting from a FontLab Studio 5 VFB file"
---

<p>vfb2tth – export TrueType hinting from a FontLab Studio 5 VFB file</p> <h2>SYNOPSIS</h2>
<pre><code>vfb2tth [options] inputpath</code></pre><h2>DESCRIPTION</h2>
<p><b>vfb2tth</b> exports the TrueType hinting of a FontLab Studio 5 VFB file in a custom high-level format, either as JSON (the default), TOML, or YAML.</p>
<p>Unless the <b>-p</b> option is given, the output is written to <i>inputpath</i>.tth.<i>format</i> in the same directory as the input file.</p>
<p>To make the TOML and YAML output formats available, vfbLib must be installed with the corresponding optional dependencies (<b>vfblib[toml]</b> or <b>vfblib[yaml]</b>, respectively).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>-f</b>, <b>--format</b> <b><i>FORMAT</i></b></dt> 
<dd>The output format: json (default), toml, or yaml.</dd> 
<dt><b>-p</b>, <b>--path</b> <b><i>PATH</i></b></dt> 
<dd>Output folder for the resulting file.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>inputpath</i></dt> 
<dd>Input file path (.vfb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vfb3ufo</b>(1), <b>vfb2json</b>(1), <b>vfbcu2qu</b>(1), <b>vfbdiff</b>(1)</p>
