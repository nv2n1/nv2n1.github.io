---
title: "textestvis(1)"
name: "textestvis"
section: "1"
letter: "t"
url: "/docs/linux/man/1-textestvis/"
description: "textestvis – visual regression tests for LaTeX"
---

<p><b>textestvis</b> - visual regression tests for LaTeX</p> <h2>SYNOPSIS</h2>
<p>textestvis [-cs] [-e ENGINE] [-d DENSITY] [PATTERN]</p><p>textestvis approve [-e ENGINE] [PATTERN]</p><p>textestvis compare [-d DENSITY] FILE FILE</p><p>textestvis perf [-cs] [-e ENGINE] FILE</p><h2>DESCRIPTION</h2>
<p>Perform visual regression tests for LaTeX documents.</p>
<dl> 
<dt><b>textestvis</b></dt> 
<dd>Creates PDF files for all tex files matching the pattern and performs a visual regression test. If no pattern is specified, all files in the current directory are tested except for files whose names begin with an underscore.</dd> 
<dt><b>textestvis approve</b></dt> 
<dd>Replaces the reference files with the test files.</dd> 
<dt><b>textestvis compare</b></dt> 
<dd>Creates a visual diff for two pdf files.</dd> 
<dt><b>textestvis perf</b></dt> 
<dd>Measures the time for creating a pdf file from the given tex file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clears cache.</dd> 
<dt><b>-s</b></dt> 
<dd>Enables shell escape.</dd> 
<dt><b>-d</b> <i>DENSITY</i></dt> 
<dd>Sets density in ppi (default 72).</dd> 
<dt><b>-e</b> <i>ENGINE</i></dt> 
<dd>Sets latex engine (default xelatex).</dd> 
<dt><b>--help</b></dt> 
<dd>Prints a help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>textestvis</b> requires ImageMagick 7.0 or later.</p> <h2>AUTHOR</h2>
<p><b>textestvis</b> was written by Friedemann Bartels. <i>https://github.com/friedemannbartels</i></p> <h2>LICENSE</h2>
<p>Copyright (c) 2022-2023 Friedemann Bartels. Free use of this software is granted under the terms of the LaTeX Project Public License version 1.3c or later.</p>
