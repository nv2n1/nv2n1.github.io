---
title: "wfindent(1)"
name: "wfindent"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wfindent/"
description: "wfindent – Indents, converts and relabels Fortran program sources"
---

<p>wfindent – Indents, converts and relabels Fortran program sources</p> <h2>SYNOPSIS</h2>
<pre><code>wfindent [OPTION]... [-] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Wfindent is a wrapper for findent(1), calling findent for each of the files. The files are overwritten by the modified version. A sanity check is made before overwriting an input file. Files that are not regular and readable and writable are silently skipped.</p> <h2>NOTE</h2>
<p>The end of the options is reached when a flag containing a '.' (e.g. 'prog.f90') is found, or when the flag '-' is found.</p>
<p>See 'man 1 findent' or 'findent -h' for the options. Only options that create a (probably modified) version of the input are effective.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable FINDENT influences the working of wfindent. If set, wfindent will use this as the location of findent.</p> <h2>EXAMPLE:</h2>
<p>wfindent -i4 *.f90</p> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
