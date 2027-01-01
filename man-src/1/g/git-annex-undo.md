---
title: "git-annex-undo(1)"
name: "git-annex-undo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-undo/"
description: "git-annex-undo – undo last change to a file or directory"
---

<p>git-annex-undo – undo last change to a file or directory</p> <h2>SYNOPSIS</h2>
<pre><code>git annex [filename|directory] ...</code></pre><h2>DESCRIPTION</h2>
<p>When passed a filename, undoes the last change that was made to that file.</p>
<p>When passed a directory, undoes the last change that was made to the contents of that directory.</p>
<p>Running undo a second time will undo the undo, returning the working tree to the same state it had before. To support undoing an undo of staged changes, any staged changes are first committed by the undo command.</p>
<p>Note that this does not undo get/drop of a file's content; it only operates on the file tree committed to git.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>The git-annex-common-options(1) can also be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
