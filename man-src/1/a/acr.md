---
title: "acr(1)"
name: "acr"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acr/"
description: "acr – autoconf replacement"
---

<p><code>acr</code> – autoconf replacement</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>acr</code></td> <td>[<code>-dDehmnprvwx</code>] [<var>-o file</var>] [<var>file</var> | <var>args</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>ACR tries to replace the autoconf functionality generating a full compatible &quot;configure&quot; script. The main difference is that ACR uses shell script instead of m4, and final generated script looks smaller, faster, easy to read and maintain.</p>
<p>There's a new concept that consists on adding simple rules. And trying to skip all programming and non-portable stuff. That breaks standarization of software packages.</p>
<dl> 
<dt><code>-d</code> <code>--debug</code></dt> 
<dd>Runs ACR in debug mode. This will show a branch tree for all command calls, allowing the developer to see if the target script is parsed properly.</dd> 
<dt><code>-D</code> <code>--dist</code></dt> 
<dd>Scans current project directory, resets to the initial state and creates a distname tarball 'pkgname-version.tar.gz'.</dd> 
<dt><code>-e</code> <code>--embed</code></dt> 
<dd>Embeds configure.acr into the final configure script.</dd> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Show the usage message to the console.</dd> 
<dt><code>-m</code> <code>--makefile</code></dt> 
<dd>Creates a sample &quot;Makefile.acr&quot; using configure.acr file.</dd> 
<dt><code>-n</code> <code>--do-nothing</code></dt> 
<dd>Do not create the final configure script.</dd> 
<dt><code>-o</code> <code>--output</code> <var>[file]</var></dt> 
<dd>Generate the configure script into a different filename.</dd> 
<dt><code>-p</code> <code>--progress-bar</code></dt> 
<dd>Show progress bar.</dd> 
<dt><code>-r</code></dt> 
<dd>Recovery mode. See acr-cat(1) for more information.</dd> 
<dt><code>-s</code></dt> 
<dd>Strip default code generation, this is flag parsing and system checks.</dd> 
<dt><code>-v</code> <code>---version</code></dt> 
<dd>Show version information.</dd> 
<dt><code>-w</code> <code>---word</code> <code>-[number]</code></dt> 
<dd>Cats the 'configure.acr' file and colorizes the desired word number.</dd> 
<dt><code>-x</code> <code>--exec</code></dt> 
<dd>Generates and executes the configure.acr directly without creating the &quot;configure&quot; file. You can also pass the cmdline flags like --prefix, etc.</dd>
</dl> <h2>SEE ALSO</h2>
<p>amr(1) acr-cat(1) acr-wrap(1) configure.acr(5) configure.amr(5)</p> <h2>AUTHOR</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
