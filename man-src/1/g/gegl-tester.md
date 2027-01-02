---
title: "gegl-tester(1)"
name: "gegl-tester"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gegl-tester/"
description: "gegl-tester – Tester tool for GEGL output"
---

<p>gegl-tester – Tester tool for GEGL output</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>gegl-tester [OPTION...]</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gegl</b></dt> 
<dd>Show GEGL Options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--data-directory</b></dt> 
<dd>Root directory of files used in the composition</dd> 
<dt><b>-r</b>, <b>--reference-directory</b></dt> 
<dd>Directory where reference images are located</dd> 
<dt><b>-o</b>, <b>--output-directory</b></dt> 
<dd>Directory where composition output and diff files are saved</dd> 
<dt><b>-p</b>, <b>--pattern</b></dt> 
<dd>Regular expression used to match names of operations to be tested</dd> 
<dt><b>-e</b>, <b>--exclusion-pattern</b></dt> 
<dd>Regular expression used to match names of operations not to be tested</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Create output for all operations using a standard composition if no composition is specified</dd>
</dl>
<p>(gegl-tester:2658): GEGL-gegl-init.c-CRITICAL **: swap parsing not done Unknown option <b>--version</b></p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gegl-tester</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gegl-tester</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gegl-tester</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
