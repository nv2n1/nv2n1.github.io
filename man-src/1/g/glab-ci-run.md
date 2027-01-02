---
title: "glab-ci-run(1)"
name: "glab-ci-run"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-run/"
description: "glab-ci-run – Create or run a new CI/CD pipeline."
---

<p>glab-ci-run – Create or run a new CI/CD pipeline.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci run [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create or run a new CI/CD pipeline.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Create pipeline on branch/ref .</p>

<p><b>--variables</b>=[] 	Pass variables to pipeline in format :.</p>

<p><b>--variables-env</b>=[] 	Pass variables to pipeline in format :.</p>

<p><b>--variables-file</b>=[] 	Pass file contents as a file variable to pipeline in format :.</p>

<p><b>-f</b>, <b>--variables-from</b>=&quot;&quot; 	JSON file containing variables for pipeline execution.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci run
glab ci run -b main
glab ci run -b main --variables-env key1:val1
glab ci run -b main --variables-env key1:val1,key2:val2
glab ci run -b main --variables-env key1:val1 --variables-env key2:val2
glab ci run -b main --variables-file MYKEY:file1 --variables KEY2:some_value
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
