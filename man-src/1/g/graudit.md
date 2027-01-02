---
title: "graudit(1)"
name: "graudit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-graudit/"
description: "graudit – source code auditing tool"
---

<p><code>graudit</code> – source code auditing tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>graudit</code></td> <td>[<code>-options</code>] <var>/path/to/scan</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>graudit</code> is a simple script and signature sets that allows you to find potential security flaws in source code using the GNU utility grep. Its arguments are as follows:</p>
<dl> 
<dt><code>-A</code></dt> 
<dd>Scan ALL files</dd> 
<dt><code>-c</code> <var>num</var></dt> 
<dd>Number of lines of context to display (Default: 2; one before and one after the matching line)</dd> 
<dt><code>-d</code> <var>database</var></dt> 
<dd>Signature database to use</dd> 
<dt><code>-h</code></dt> 
<dd>Print short help message</dd> 
<dt><code>-i</code></dt> 
<dd>Case in-sensitive search</dd> 
<dt><code>-l</code></dt> 
<dd>Lists available database</dd> 
<dt><code>-L</code></dt> 
<dd>Prints line numbers in a paste friendly format for vim</dd> 
<dt><code>-v</code></dt> 
<dd>Print version number</dd> 
<dt><code>-x</code></dt> 
<dd>Exclude files matching this pattern</dd> 
<dt><code>-z</code></dt> 
<dd>Supress colors</dd> 
<dt><code>-Z</code></dt> 
<dd>High contrast colors</dd> 
<dt><var>/path/to/scan</var></dt> 
<dd>Directory or files to scan</dd>
</dl>
<p>By default, graudit will scan most files and directories (excluding *.gz, *.zip, *.gif, *.jpg, *.png, .svn/, .git/ and .CVS/) under /path/to/scan using the default signature database and display two lines of context using the standard grep colors. Running graudit some/dir/ is the same as running graudit -c 1 -d default some/dir/</p> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if a signature match is found and 1 otherwise. An exit status of 2 means an error occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1)(graudit(7))</p> <h2>AUTHORS</h2>
<p><code>graudit</code> was written by Eldar Marcussen - http://www.justanotherhacker.com.</p>
