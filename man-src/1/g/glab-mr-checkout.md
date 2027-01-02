---
title: "glab-mr-checkout(1)"
name: "glab-mr-checkout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-checkout/"
description: "glab-mr-checkout – Check out an open merge request."
---

<p>glab-mr-checkout – Check out an open merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr checkout [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Check out an open merge request.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Check out merge request with name .</p>

<p><b>-u</b>, <b>--set-upstream-to</b>=&quot;&quot; 	Set tracking of checked-out branch to [REMOTE/]BRANCH.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr checkout 1
$ glab mr checkout branch
$ glab mr checkout 12 --branch todo-fix
$ glab mr checkout new-feature --set-upstream-to=upstream/main
# Uses the checked-out branch
$ glab mr checkout
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
