---
title: "pyside6-svgtoqml(1)"
name: "pyside6-svgtoqml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-svgtoqml/"
description: "pyside6-svgtoqml – svgtoqml"
---

<p>pyside6-svgtoqml – svgtoqml</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;executable_name&gt; [options] input [output]</code></pre><h2>DESCRIPTION</h2>
<p>SVG to QML converter</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-c</b>, <b>--curve-renderer</b></dt> 
<dd>Use the curve renderer in generated QML.</dd> 
<dt><b>-a</b>, <b>--asynchronous-shapes</b></dt> 
<dd>Enable asynchronous mode in the generated Shape items.</dd> 
<dt><b>-p</b>, <b>--optimize-paths</b></dt> 
<dd>Optimize paths for the curve renderer.</dd> 
<dt><b>-t</b>, <b>--type-name</b> &lt;typename&gt;</dt> 
<dd>Use &lt;typename&gt; for Shape.</dd> 
<dt><b>--copyright-statement</b> &lt;string&gt;</dt> 
<dd>Add &lt;string&gt; as a comment at the start of the generated file.</dd> 
<dt><b>--outline-stroke-mode</b></dt> 
<dd>Stroke the outline (contour) of the filled shape instead of the original path. Also sets optimize-paths.</dd> 
<dt><b>--asset-output-directory</b> &lt;directory&gt;</dt> 
<dd>If the SVG refers to external or embedded files, such as images, these will be copied into the same directory as the output QML file by default. Set the asset output directory to override the location.</dd> 
<dt><b>--asset-output-prefix</b> &lt;prefix&gt;</dt> 
<dd>If the SVG refers to external or embedded files, such as images, these will be copied to files with unique identifiers. By default, the files will be prefixed with &quot;svg_asset_&quot;. Set the asset output prefix to override the prefix.</dd> 
<dt><b>--keep-external-paths</b></dt> 
<dd>Any paths to external files will be retained in the QML output. The paths will be reformatted as relative to the output file. If this is not enabled, copies of the file will be saved to the asset output directory. Embedded data will still be saved to files, even if this option is set.</dd> 
<dt><b>--no-assume-trusted-source</b></dt> 
<dd>When parsing the SVG, this enables certain checks and restrictions which are not enabled by default.</dd> 
<dt><b>-v</b>, <b>--view</b></dt> 
<dd>Display the generated QML in a window. This is the default behavior if no output file is specified.</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>SVG file to read.</dd> 
<dt>output</dt> 
<dd>QML file to write.</dd>
</dl>
