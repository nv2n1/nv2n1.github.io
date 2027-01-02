---
title: "glab-ci-get(1)"
name: "glab-ci-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-get/"
description: "glab-ci-get – Get JSON of a running CI/CD pipeline on the current or other specified branch."
---

<p>glab-ci-get – Get JSON of a running CI/CD pipeline on the current or other specified branch.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci get [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get JSON of a running CI/CD pipeline on the current or other specified branch.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Check pipeline status for a branch. (Default: current branch)</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output. Options: text, json.</p>

<p><b>-p</b>, <b>--pipeline-id</b>=0 	Provide pipeline ID.</p>

<p><b>-d</b>, <b>--with-job-details</b>[=false] 	Show extended job information.</p>

<p><b>--with-variables</b>[=false] 	Show variables in pipeline. Requires the Maintainer role.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci get
glab ci -R some/project -p 12345
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
