---
title: "repo-grep(1)"
name: "repo-grep"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-grep/"
description: "repo – repo grep – manual page for repo grep"
---

<p>repo – repo grep - manual page for repo grep</p> <h2>SYNOPSIS</h2>
<pre><code>repo grep {pattern | -e pattern} [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Print lines matching a pattern</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl> <h3>Sources:</h3>
<dl> 
<dt><b>--cached</b></dt> 
<dd>Search the index, instead of the work tree</dd> 
<dt><b>-r</b> TREEish, <b>--revision</b>=<i>TREEish</i></dt> 
<dd>Search TREEish, instead of the work tree</dd>
</dl> <h3>Pattern:</h3>
<dl> 
<dt><b>-e</b> PATTERN</dt> 
<dd>Pattern to search for</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore case differences</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>Process binary files as if they were text</dd> 
<dt><b>-I</b></dt> 
<dd>Don't match the pattern in binary files</dd> 
<dt><b>-w</b>, <b>--word-regexp</b></dt> 
<dd>Match the pattern only at word boundaries</dd> 
<dt><b>-v</b>, <b>--invert-match</b></dt> 
<dd>Select non-matching lines</dd> 
<dt><b>-G</b>, <b>--basic-regexp</b></dt> 
<dd>Use POSIX basic regexp for patterns (default)</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>Use POSIX extended regexp for patterns</dd> 
<dt><b>-F</b>, <b>--fixed-strings</b></dt> 
<dd>Use fixed strings (not regexp) for pattern</dd>
</dl> <h3>Pattern Grouping:</h3>
<dl> 
<dt><b>--all-match</b></dt> 
<dd>Limit match to lines that have all patterns</dd> 
<dt><b>--and</b>, <b>--or</b>, <b>--not</b></dt> 
<dd>Boolean operators to combine patterns</dd> 
<dt>-(, -)</dt> 
<dd>Boolean operator grouping</dd>
</dl> <h3>Output:</h3>
<dl> 
<dt><b>-n</b></dt> 
<dd>Prefix the line number to matching lines</dd> 
<dt><b>-C</b> CONTEXT</dt> 
<dd>Show CONTEXT lines around match</dd> 
<dt><b>-B</b> CONTEXT</dt> 
<dd>Show CONTEXT lines before match</dd> 
<dt><b>-A</b> CONTEXT</dt> 
<dd>Show CONTEXT lines after match</dd> 
<dt><b>-l</b>, <b>--name-only</b>, <b>--files-with-matches</b></dt> 
<dd>Show only file names containing matching lines</dd> 
<dt><b>-L</b>, <b>--files-without-match</b></dt> 
<dd>Show only file names not containing matching lines</dd>
</dl>
<p>Run `repo help grep` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>Search for the specified patterns in all project files.</p>
<p>Boolean Options</p>
<p>The following options can appear as often as necessary to express the pattern to locate:</p>
<p><b>-e</b> PATTERN</p>
<p><b>--and</b>, <b>--or</b>, <b>--not</b>, -(, -)</p>
<p>Further, the <b>-r</b>/--revision option may be specified multiple times in order to scan multiple trees. If the same file matches in more than one tree, only the first result is reported, prefixed by the revision name it was found under.</p>
<p>Examples</p>
<p>Look for a line that has '#define' and either 'MAX_PATH or 'PATH_MAX':</p>
<dl> 
 
<dd>repo grep <b>-e</b> '#define' <b>--and</b> -\( <b>-e</b> MAX_PATH <b>-e</b> PATH_MAX \)</dd>
</dl>
<p>Look for a line that has 'NODE' or 'Unexpected' in files that contain a line that matches both expressions:</p>
<dl> 
 
<dd>repo grep <b>--all-match</b> <b>-e</b> NODE <b>-e</b> Unexpected</dd>
</dl>
