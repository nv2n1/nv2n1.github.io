---
title: "glab-mr-merge(1)"
name: "glab-mr-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-merge/"
description: "glab-mr-merge – Merge or accept a merge request."
---

<p>glab-mr-merge – Merge or accept a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr merge { | } [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Merge or accept a merge request.</p>

 <h2>OPTIONS</h2>
<p><b>--auto-merge</b>[=true] 	Set auto-merge.</p>

<p><b>-m</b>, <b>--message</b>=&quot;&quot; 	Custom merge commit message.</p>

<p><b>-r</b>, <b>--rebase</b>[=false] 	Rebase the commits onto the base branch.</p>

<p><b>-d</b>, <b>--remove-source-branch</b>[=false] 	Remove source branch on merge.</p>

<p><b>--sha</b>=&quot;&quot; 	Merge commit SHA.</p>

<p><b>-s</b>, <b>--squash</b>[=false] 	Squash commits on merge.</p>

<p><b>--squash-message</b>=&quot;&quot; 	Custom squash commit message.</p>

<p><b>-y</b>, <b>--yes</b>[=false] 	Skip submission confirmation prompt.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr merge 235
$ glab mr accept 235
# Finds open merge request from current branch
$ glab mr merge
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
