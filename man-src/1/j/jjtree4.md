---
title: "jjtree4(1)"
name: "jjtree4"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jjtree4/"
description: "javacc – a java compiler compiler"
---

<p>javacc – a java compiler compiler</p> <h2>SYNOPSIS</h2>
<p>javacc [option-settings] [inputfile]</p><p>jjtree [option-settings] [inputfile]</p><p>jjdoc [inputfile]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>javacc</b>, <b>jjtree</b> and <b>jjdoc</b> commands.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>javacc</b> is a parser generator for use with Java</p>
<p><b>jjtree</b> is a tree builder for javacc</p>
<p><b>jjdoc</b> is a documentation generator javacc</p> <h2>OPTIONS</h2>
<p><b>javacc</b>, <b>jjtree</b> or <b>jjdoc</b> without any argument prints a small help with the list of available options.</p>
<p>&quot;option-settings&quot; is a sequence of settings separated by spaces. Each option setting must be of one of the following forms:</p>
<p><b>-optionname=value</b> (e.g. -STATIC=false)</p>
<p><b>-optionname:value</b> (e.g. -STATIC:false)</p>
<p><b>-optionname</b> (equivalent to -optionname=true. e.g., -STATIC)</p>
<p><b>-NOoptionname</b> (equivalent to -optionname=false. e.g., -NOSTATIC)</p>
<p>Option settings are not case-sensitive, so one can say <b>-nOsTaTiC</b> instead of <b>-NOSTATIC</b>. Option values must be appropriate for the corresponding option, and must be either an integer or a string value.</p>
<p>For a list of available options, please refer to the command's internal help.</p> <h2>EXAMPLE</h2>
<p><b>% javacc -STATIC=false -LOOKAHEAD:2 -debug_parser mygrammar.jj</b></p>
<p><b>% jjtree -STATIC=false mygrammar.jjt</b></p>
<p><b>% jjdoc mygrammar.jj</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Nicolas Sabouret nico@debian.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p>
