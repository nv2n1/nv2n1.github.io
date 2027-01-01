---
title: "git-annex-dropunused(1)"
name: "git-annex-dropunused"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-dropunused/"
description: "git-annex-dropunused – drop unused file content"
---

<p>git-annex-dropunused – drop unused file content</p> <h2>SYNOPSIS</h2>
<pre><code>git annex dropunused [number|range ...]</code></pre><h2>DESCRIPTION</h2>
<p>Drops the data corresponding to the numbers, as listed by the last <b>git annex unused</b></p>
<p>You can also specify ranges of numbers, such as &quot;1-1000&quot;. Or, specify &quot;all&quot; to drop all unused data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from=remote</b></dt> 
 
 
<dd>Rather than dropping the unused files from the local repository, drop them from the remote repository.</dd> 
<dt><b>--force</b></dt> 
<dd>Use this option with care! It bypasses safety checks, and forces git-annex to delete the content of the specified files, even from the last repository that is storing their content. Data loss can result from using this option.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Runs multiple drop jobs in parallel. This is particularly useful when git-annex has to contact remotes to check if it can drop content. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unused(1)</p>
<p>git-annex-drop(1)</p>
<p>git-annex-copy(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
