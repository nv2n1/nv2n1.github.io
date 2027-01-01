---
title: "memoize-clean(1)"
name: "memoize-clean"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memoize-clean/"
description: "memoize-clean.pl, memoize-clean.py – Remove (stale) memo and extern files"
---

<p>memoize-clean.pl, memoize-clean.py – Remove (stale) memo and extern files</p> <h2>SYNOPSIS</h2>
<p>memoize-clean.pl [OPTIONS] [document1.mmz ...]</p><p>memoize-clean.py [OPTIONS] [document1.mmz ...]</p><h2>DESCRIPTION</h2>
<p><b>memoize-clean</b> is a script accompanying Memoize, a TeX package which allows the author to reuse the results of compilation-intensive code such as TikZ pictures.</p>
<p>By default, this script removes stale memo and extern files. A stale memo or extern is an extern produced during a compilation of a previous version of the document which was neither used nor produced during the last compilation of the document. Typically, stale files arise when we change the memoized code (or its context).</p>
<p><b>memoize-clean.pl</b> removes all memo and extern files with prefixes mentioned in the listed <b>.mmz</b> files and by options <b>--prefix</b> which are not explicitly mentioned in the <b>.mmz</b> files.</p>
<p>Before deleting anything, <b>memoize-clean.pl</b> lists all the files it would delete and asks for confirmation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p, --prefix</b></dt> 
<dd>Add a memo/extern prefix for cleaning. This option may be given multiple times.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Remove all memos and externs, rather than only the stale ones.</dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Do not ask for confirmation.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don’t describe what’s happening.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show the Memoize version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="https://ctan.org/pkg/memoize">Memoize manual</a>, section 6.6.3.</p>
