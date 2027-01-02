---
title: "glab-ci-lint(1)"
name: "glab-ci-lint"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-lint/"
description: "glab-ci-lint – Checks if your .gitlab-ci.yml file is valid."
---

<p>glab-ci-lint – Checks if your <b>.gitlab-ci.yml</b> file is valid.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci lint [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Checks if your <b>.gitlab-ci.yml</b> file is valid.</p>

 <h2>OPTIONS</h2>
<p><b>--dry-run</b>[=false] 	Run pipeline creation simulation.</p>

<p><b>--include-jobs</b>[=false] 	Response includes the list of jobs that would exist in a static check or pipeline simulation.</p>

<p><b>--ref</b>=&quot;&quot; 	When 'dry-run' is true, sets the branch or tag context for validating the CI/CD YAML configuration.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Uses .gitlab-ci.yml in the current directory
$ glab ci lint
$ glab ci lint .gitlab-ci.yml
$ glab ci lint path/to/.gitlab-ci.yml
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
