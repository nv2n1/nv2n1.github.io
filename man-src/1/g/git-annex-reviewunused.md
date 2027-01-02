---
title: "git-annex-reviewunused(1)"
name: "git-annex-reviewunused"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-reviewunused/"
description: "git-annex-reviewunused – interactively process 'git annex unused' output"
---

<p>git-annex-reviewunused – interactively process 'git annex unused' output</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>git annex reviewunused [--just-print] [--from=REMOTE] [--used-refspec=USEDREFSPEC]</code></pre><h2>DESCRIPTION</h2>
<p>This program lets you interactively review unused files in a git annex repository, choosing which you'd like to drop. By running <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), it provides more information about unused files than does <b>git annex</b> <b>unused</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--just-print</b></dt> 
<dd>Run non-interactively: gather and print information about unused files, and then exit.</dd> 
<dt><b>--from=</b><i>REMOTE</i></dt> 
<dd>Passed on to <b>git annex unused</b>.</dd> 
<dt><b>--used-refspec=</b><i>USEDREFSPEC</i></dt> 
<dd>Passed on to <b>git annex unused</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 if there are no unused files left at time of program exit, 1 if there are.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-annex-unused/">git-annex-unused</a></b>(1), <b><a href="/docs/linux/man/1-git-annex-dropunused/">git-annex-dropunused</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
