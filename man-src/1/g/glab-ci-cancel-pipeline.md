---
title: "glab-ci-cancel-pipeline(1)"
name: "glab-ci-cancel-pipeline"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-cancel-pipeline/"
description: "glab-ci-cancel-pipeline – Cancel CI/CD pipelines."
---

<p>glab-ci-cancel-pipeline – Cancel CI/CD pipelines.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci cancel pipeline [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Cancel CI/CD pipelines.</p>

 <h2>OPTIONS</h2>
<p><b>--dry-run</b>[=false] 	Simulates process, but does not cancel anything.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci cancel pipeline 1504182795
glab ci cancel pipeline 1504182795,1504182796
glab ci cancel pipeline &quot;1504182795 1504182796&quot;
glab ci cancel pipeline 1504182795,1504182796 --dry-run
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci-cancel(1)</b></p>
