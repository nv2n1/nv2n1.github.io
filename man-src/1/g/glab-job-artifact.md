---
title: "glab-job-artifact(1)"
name: "glab-job-artifact"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-job-artifact/"
description: "glab-job-artifact – Download all artifacts from the last pipeline."
---

<p>glab-job-artifact – Download all artifacts from the last pipeline.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab job artifact [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Download all artifacts from the last pipeline.</p>

 <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--path</b>=&quot;./&quot; 	Path to download the artifact files.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab job artifact main build
glab job artifact main deploy --path=&quot;artifacts/&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-job(1)</b></p>
