---
title: "git-annex-uninit(1)"
name: "git-annex-uninit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-uninit/"
description: "git-annex-uninit – de-initialize git-annex and clean out repository"
---

<p>git-annex-uninit – de-initialize git-annex and clean out repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex uninit</code></pre><h2>DESCRIPTION</h2>
<p>Use this to stop using git annex. It will unannex every file in the repository, and remove all of git-annex's other data, leaving you with a git repository plus the previously annexed files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unannex(1)</p>
<p>git-annex-init(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
