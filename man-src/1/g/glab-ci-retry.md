---
title: "glab-ci-retry(1)"
name: "glab-ci-retry"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-retry/"
description: "glab-ci-retry – Retry a CI/CD job."
---

<p>glab-ci-retry – Retry a CI/CD job.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci retry [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Retry a CI/CD job.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	The branch to search for the job. Default: current branch.</p>

<p><b>-p</b>, <b>--pipeline-id</b>=0 	The pipeline ID to search for the job.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab ci retry
# Interactively select a job to retry.
$ glab ci retry 224356863
# Retry job with ID 224356863
$ glab ci retry lint
# Retry job with the name 'lint'
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
