---
title: "git-annex-lock(1)"
name: "git-annex-lock"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-lock/"
description: "git-annex-lock – lock files to prevent modification"
---

<p>git-annex-lock – lock files to prevent modification</p> <h2>SYNOPSIS</h2>
<pre><code>git annex lock [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Lock the specified annexed files, to prevent them from being modified. When no files are specified, all annexed files in the current directory are locked.</p>
<p>Locking a file changes how it is stored in the git repository (from a pointer file to a symlink), so this command will make a change that you can commit.</p> <h2>OPTIONS</h2>
<dl> 
<dt>file matching options</dt> 
 
 
<dd>The git-annex-matching-options(1) can be used to specify files to lock.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-unlock(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
