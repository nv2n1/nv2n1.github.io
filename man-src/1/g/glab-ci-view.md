---
title: "glab-ci-view(1)"
name: "glab-ci-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-view/"
description: "glab-ci-view – View, run, trace, log, and cancel CI/CD job's current pipeline."
---

<p>glab-ci-view – View, run, trace, log, and cancel CI/CD job's current pipeline.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci view [branch/tag] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Supports viewing, running, tracing, and canceling jobs.</p>

<p>Use arrow keys to navigate jobs and logs.</p>
<ul> <li>'Enter' to toggle through a job's logs / traces, or display a child pipeline. Trigger jobs are marked with a '»'.</li> <li>'Esc' or 'q' to close the logs or trace, or return to the parent pipeline.</li> <li>'Ctrl+R', 'Ctrl+P' to run, retry, or play a job. Use 'Tab' or arrow keys to navigate the modal, and 'Enter' to confirm.</li> <li>'Ctrl+D' to cancel a job. If the selected job isn't running or pending, quits the CI/CD view.</li> <li>'Ctrl+Q' to quit the CI/CD view.</li> <li>'Ctrl+Space' to suspend application and view the logs. Similar to 'glab pipeline ci trace'. Supports vi style bindings and arrow keys for navigating jobs and logs.   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--branch</b>=&quot;&quot; 	Check pipeline status for a branch or tag. Defaults to the current branch.</p>

<p><b>-w</b>, <b>--web</b>[=false] 	Open pipeline in a browser. Uses default browser, or browser specified in BROWSER variable.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab pipeline ci view   # Uses current branch
glab pipeline ci view master  # Get latest pipeline on master branch
glab pipeline ci view -b master  # just like the second example
glab pipeline ci view -b master -R profclems/glab  # Get latest pipeline on master branch of profclems/glab repo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
