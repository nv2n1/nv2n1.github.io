---
title: "patsopt(1)"
name: "patsopt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patsopt/"
description: "patsopt – ATS2 to C compiler"
---

<p>patsopt – ATS2 to C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>patsopt [&lt;options&gt;] [-o &lt;file&gt;] &lt;specifications&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>patsopt</b> is the compiler from ATS2 to C. It is most commonly invoked by <b>patscc</b> which is the preferred frontend for compiling ATS2 code. If no output filename is specified then the default is standard output. The output option <b>-o &lt;file&gt;</b> must be specified before any other specifications are given.</p> <h2>OPTIONS</h2>
<p><b>patsopt</b> takes a number of commands with parameters to determine its behavior:</p>
<dl> 
<dt><b>--depgen</b></dt> 
<dd>Generate dependency lists.</dd> 
<dt><b>--gline</b></dt> 
<dd>Generate line pragma information in target code.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print the usage information.</dd> 
<dt><b>--taggen</b></dt> 
<dd>Generate tagging information on syntactic entities.</dd> 
<dt><b>-tc, --typecheck</b></dt> 
<dd>Typecheck the given ATS source files, but go no further.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show ATS2/Postiats version and gcc version.</dd>
</dl> <h2>SPECIFICATIONS</h2>
<p><b>patsopt</b> takes a number of command-line specifications of the files it is to process.</p>
<dl> 
<dt><b>-d, --dynamic &lt;filenames&gt;</b></dt> 
<dd>Dynamically load the filenames.</dd> 
<dt><b>-o, --output &lt;filename&gt;</b></dt> 
<dd>Specify the output filename.</dd> 
<dt><b>-s, --static &lt;filenames&gt;</b></dt> 
<dd>Statically load the filenames.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>patsopt -o test.c -d test.dats</b></p>
<p>Compile test.dats to a C file.</p>
<p><b>patsopt -tc -d test.dats</b></p>
<p>Typecheck test.dats only.</p> <h2>SEE ALSO</h2>
<p><b>patscc</b>(1), <br/> These programs are documented fully by <b>The ATS2/Postiats user's manual</b> available via the web at http://www.ats-lang.org/</p> <h2>AUTHOR</h2>
<p>patsopt was written by Hongwei Xi.</p>
<p>This manual page was written by Matthew Danish &lt;mrd@debian.org&gt;, for the Debian project (and may be used by others).</p>
