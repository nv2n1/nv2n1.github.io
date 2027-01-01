---
title: "git-annex-unannex(1)"
name: "git-annex-unannex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-unannex/"
description: "git-annex-unannex – undo accidental add command"
---

<p>git-annex-unannex – undo accidental add command</p> <h2>SYNOPSIS</h2>
<pre><code>git annex unannex [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this to undo an accidental <b>git annex add</b> command. It puts the file back how it was before the add.</p>
<p>Note that for safety, the content of the file remains in the annex, until you use <b>git annex unused</b> and <b>git annex dropunused</b>.</p>
<p>This is not the command you should use if you intentionally added a file some time ago, and don't want its contents any more. In that case you should use <b>git annex drop</b> instead, and you can also <b>git rm</b> the file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fast</b></dt> 
 
 
<dd>Normally this does a slow copy of the file. In <b>--fast</b> mode, it instead makes a hard link from the file to the content in the annex. But use --fast mode with caution, because editing the file will change the content in the annex.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>file matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify files to unannex.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
