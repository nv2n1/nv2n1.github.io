---
title: "glab-ci-run-trig(1)"
name: "glab-ci-run-trig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-run-trig/"
description: "glab-ci-run-trig – Run a CI/CD pipeline trigger."
---

<p>glab-ci-run-trig – Run a CI/CD pipeline trigger.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci run-trig [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Run a CI/CD pipeline trigger.</p>

 <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Create pipeline on branch or reference .</p>

<p><b>-t</b>, <b>--token</b>=&quot;&quot; 	Pipeline trigger token. Can be omitted only if the <b>CI_JOB_TOKEN</b> environment variable is set.</p>

<p><b>--variables</b>=[] 	Pass variables to pipeline in the format :.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci run-trig -t xxxx
glab ci run-trig -t xxxx -b main
glab ci run-trig -t xxxx -b main --variables key1:val1
glab ci run-trig -t xxxx -b main --variables key1:val1,key2:val2
glab ci run-trig -t xxxx -b main --variables key1:val1 --variables key2:val2
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
