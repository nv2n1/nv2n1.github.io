---
title: "generate-intr-body(1)"
name: "generate-intr-body"
section: "1"
letter: "g"
url: "/docs/linux/man/1-generate-intr-body/"
description: "generate-intr-body – generate Theme-D-Intr body"
---

<p>generate-intr-body – generate Theme-D-Intr body</p> <h2>SYNOPSIS</h2>
<pre><code>generate-intr-body [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>generate-intr-body</b> generates a Theme-D-Intr body file for an application.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <b><i>INPUTFILE</i></b></dt> 
<dd>Specify the input file. The default is <i>intr-imports.scm</i>. The input file specifies which classes and procedures are imported for the application.</dd> 
<dt><b>-m</b> <b><i>MODULENAME</i></b></dt> 
<dd>Specify the Theme-D module name of the G-Golf import module. The default is <b>_intr-imports.</b></dd> 
<dt><b>--no-check</b></dt> 
<dd>Disable some internal checks.</dd> 
<dt><b>--no-methods</b></dt> 
<dd>Do not generate Theme-D methods for the imported procedures.</dd> 
<dt><b>-o</b> <b><i>OUTPUTFILE</i></b></dt> 
<dd>Specify the output file name. The default is <b>_intr-imports.thb.</b></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>_intr-imports.scm</i></dt> 
<dd>The default specification file for the G-Golf imports.</dd> 
<dt><i>_intr-imports.thb</i></dt> 
<dd>The default body file for the G-Golf imports.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>generate-intr-interface</b>(1), <b>generate-intr-target-module</b>(1)</p>
