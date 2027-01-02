---
title: "glab-ci-status(1)"
name: "glab-ci-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-status/"
description: "glab-ci-status – View a running CI/CD pipeline on current or other branch specified."
---

<p>glab-ci-status – View a running CI/CD pipeline on current or other branch specified.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci status [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View a running CI/CD pipeline on current or other branch specified.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Check pipeline status for a branch. Default: current branch.</p>

<p><b>-c</b>, <b>--compact</b>[=false] 	Show status in compact format.</p>

<p><b>-l</b>, <b>--live</b>[=false] 	Show status in real time until the pipeline ends.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci status --live
# A more compact view
glab ci status --compact
# Get the pipeline for the main branch
glab ci status --branch=main
# Get the pipeline for the current branch
glab ci status
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
