---
title: "glab-mr-rebase(1)"
name: "glab-mr-rebase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-rebase/"
description: "glab-mr-rebase – Rebase the source branch of a merge request against its target branch."
---

<p>glab-mr-rebase – Rebase the source branch of a merge request against its target branch.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr rebase [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>If you don't have permission to push to the merge request's source branch, you'll get a 403 Forbidden response.</p>

 <h2>OPTIONS</h2>
<p><b>--skip-ci</b>[=false] 	Rebase merge request while skipping CI/CD pipeline.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr rebase 123
# Get from current branch
$ glab mr rebase
$ glab mr rebase branch
$ glab mr rebase branch --skip-ci
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
