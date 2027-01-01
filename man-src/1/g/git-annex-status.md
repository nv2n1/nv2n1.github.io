---
title: "git-annex-status(1)"
name: "git-annex-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-status/"
description: "git-annex-status – show the working tree status (deprecated)"
---

<p>git-annex-status – show the working tree status (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>git annex status [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Similar to <b>git status --short</b>, this command displays the status of the files in the working tree.</p>
<p>Show files that are not checked into git (?), deleted (D), modified (M), added but not committed (A), and type changed/unlocked (T).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ignore-submodules=when</b></dt> 
 
 
<dd>This option is passed on to git status, see its man page for details.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p><a href="/docs/linux/man/1-git-status/">git-status</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
