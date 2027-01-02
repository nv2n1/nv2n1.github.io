---
title: "polyc(1)"
name: "polyc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polyc/"
description: "polyc – Compile and link a Standard ML program using Poly/ML"
---

<p>polyc – Compile and link a Standard ML program using Poly/ML</p> <h2>SYNOPSIS</h2>
<pre><code>polyc sourcefile</code></pre><h2>DESCRIPTION</h2>
<p><i>polyc</i> is a script that compiles a Standard ML program using the Poly/ML compiler and creates an executable program from it. It can also be used to link object files created using the PolyML.export function with the Poly/ML libraries or to produce an object file. When used to compile a Standard ML program it expects the main function to be called &quot;main&quot; e.g. fun main() = print &quot;Hello World\n&quot;;</p>
<p>If the source file is a text file it is assumed to be ML source. If it is a binary file it is assumed to be an object file and will be linked with the Poly/ML library.</p> <h2>OPTIONS</h2>
<p><b>-c </b> Compile but do not link. The object file is written to a file whose name is based on the source file name with any extension replaced with .o</p>
<dl> 
<dt><b>-o</b><i> output</i></dt> 
<dd>Write the executable file to &quot;output&quot;.</dd> 
<dt><b>--help</b><i></i></dt> 
<dd>Write a list of the arguments and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://www.polyml.org</b> The Poly/ML web site.</p>
