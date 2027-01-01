---
title: "mkdoc(3)"
name: "mkdoc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc/"
description: "mkdoc – Source code documentation extractor/converter application"
---

<p>mkdoc – Source code documentation extractor/converter application</p> <h2>SYNOPSIS</h2>
<p>mkdoc --help</p><p>mkdoc --version</p><p>mkdoc --license</p><p>mkdoc input output ?--css cssfile?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This document describes <b>mkdoc</b>, an application to extract documentation embedded in source code files, be they &quot;<i>.tcl</i>&quot;, or other.</p> <h2>COMMAND LINE</h2>
<dl> 
<dt><b>mkdoc</b> <b>--help</b></dt> 
<dd>The application prints a short help to standard output and exits.</dd> 
<dt><b>mkdoc</b> <b>--version</b></dt> 
<dd>The application prints its version number to standard output and exits.</dd> 
<dt><b>mkdoc</b> <b>--license</b></dt> 
<dd>The application prints its license to standard output and exits.</dd> 
<dt><b>mkdoc</b> <i>input</i> <i>output</i> ?<b>--css</b> <i>cssfile</i>?</dt> 
<dd>The application reads the <i>input</i> file, extracts the embedded documentation, and writes it to the <i>output</i> file. <p>If the output file is not a &quot;<i>.md</i>&quot; file the extracted documentation is converted to HTML before being written.</p> <p>When generating and writing HTML the default CSS stylesheet can be overridden by specifying the path to a custom stylesheet via option <b>--css</b>.</p> <p>If the input file is a &quot;<i>.md</i>&quot; file it is expected to contain Markdown as-is, instead of Markdown embedded into code.</p> <p>On the other side, when the file is considered code then the documentation is expected to be contained in all lines starting with the marker <b>#'</b>. For script languages like Tcl the <b>#</b> character of this marker means that the documentation is contained in the so-flagged comments. For other languages the marker and documentation may have to be embedded into multi-line comments.</p> </dd>
</dl> <h2>EXAMPLES</h2> <pre>    # Create HTML manual for a CPP file using a custom style sheet
    mkdoc sample.cpp sample.html --css manual.css
    # Extract the documentation from code as simple Markdown, ready to be processed
    # further, for example with pandoc, or similar
    mkdoc sample.cpp sample.md
    # Convert a Markdown file to HTML
    mkdoc sample.md sample.html
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such to the author of this package. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>CODE COPYRIGHT</h2>
<p>BSD License type:</p>
<p>The following terms apply to all files a ssociated with the software unless explicitly disclaimed in individual files.</p>
<p>The authors hereby grant permission to use, copy, modify, distribute, and license this software and its documentation for any purpose, provided that existing copyright notices are retained in all copies and that this notice is included verbatim in any distributions. No written agreement, license, or royalty fee is required for any of the authorized uses. Modifications to this software may be copyrighted by their authors and need not follow the licensing terms described here, provided that the new terms are clearly indicated on the first page of each file where they apply.</p>
<p>In no event shall the authors or distributors be liable to any party for direct, indirect, special, incidental, or consequential damages arising out of the use of this software, its documentation, or any derivatives thereof, even if the authors have been advised of the possibility of such damage.</p>
<p>The authors and distributors specifically disclaim any warranties, including, but not limited to, the implied warranties of merchantability, fitness for a particular purpose, and non-infringement. This software is provided on an &quot;as is&quot; basis, and the authors and distributors have no obligation to provide maintenance, support, updates, enhancements, or modifications.</p>
<p><i>RESTRICTED RIGHTS</i>: Use, duplication or disclosure by the government is subject to the restrictions as set forth in subparagraph (c) (1) (ii) of the Rights in Technical Data and Computer Software Clause as DFARS 252.227-7013 and FAR 52.227-19.</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2019-2022, Detlef Groth &lt;detlef(at)dgroth(dot)de&gt;
</pre>
