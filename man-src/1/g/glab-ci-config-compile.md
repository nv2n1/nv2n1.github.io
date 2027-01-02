---
title: "glab-ci-config-compile(1)"
name: "glab-ci-config-compile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-config-compile/"
description: "glab-ci-config-compile – View the fully expanded CI/CD configuration."
---

<p>glab-ci-config-compile – View the fully expanded CI/CD configuration.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci config compile [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View the fully expanded CI/CD configuration.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Uses .gitlab-ci.yml in the current directory
$ glab ci config compile
$ glab ci config compile .gitlab-ci.yml
$ glab ci config compile path/to/.gitlab-ci.yml
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci-config(1)</b></p>
