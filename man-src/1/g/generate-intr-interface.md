---
title: "generate-intr-interface(1)"
name: "generate-intr-interface"
section: "1"
letter: "g"
url: "/docs/linux/man/1-generate-intr-interface/"
description: "generate-intr-interface – generate Theme-D-Intr interface"
---

<p>generate-intr-interface – generate Theme-D-Intr interface</p> <h2>SYNOPSIS</h2>
<pre><code>generate-intr-interface [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>generate-intr-interface</b> generates a Theme-D-Intr interface file for an application.</p>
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
<dd>Specify the output file name. The default is <b>_intr-imports.thi.</b></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>_intr-imports.scm</i></dt> 
<dd>The default specification file for the G-Golf imports.</dd> 
<dt><i>_intr-imports.thi</i></dt> 
<dd>The default interface file for the G-Golf imports.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>generate-intr-body</b>(1), <b>generate-intr-target-module</b>(1)</p>
