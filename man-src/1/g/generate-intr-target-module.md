---
title: "generate-intr-target-module(1)"
name: "generate-intr-target-module"
section: "1"
letter: "g"
url: "/docs/linux/man/1-generate-intr-target-module/"
description: "generate-intr-target-module – generate Theme-D-Intr target Scheme module"
---

<p>generate-intr-target-module – generate Theme-D-Intr target Scheme module</p> <h2>SYNOPSIS</h2>
<pre><code>generate-intr-target-module [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>generate-intr-target-module</b> generates a Theme-D-Intr target Scheme module file for an application.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--declarative</b></dt> 
<dd>Make the target module declarative. This option can only be used if you have configured Theme-D-Intr to use Guile 3.0.</dd> 
<dt><b>-i</b> <b><i>INPUTFILE</i></b></dt> 
<dd>Specify the input file. The default is <i>intr-imports.scm</i>. The input file specifies which classes and procedures are imported for the application.</dd> 
<dt><b>-m</b> <b><i>MODULENAME</i></b></dt> 
<dd>Specify the Scheme module name of the G-Golf import module. The default is <b>(_intr-imports-target).</b></dd> 
<dt><b>-o</b> <b><i>OUTPUTFILE</i></b></dt> 
<dd>Specify the output file name. The default is <b>_intr-imports-target.scm.</b></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>_intr-imports.scm</i></dt> 
<dd>The default specification file for the G-Golf imports.</dd> 
<dt><i>_intr-imports-target.scm</i></dt> 
<dd>The default Scheme module file for the G-Golf imports.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>generate-intr-interface</b>(1), <b>generate-intr-target-module</b>(1)</p>
