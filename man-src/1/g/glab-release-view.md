---
title: "glab-release-view(1)"
name: "glab-release-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-release-view/"
description: "glab-release-view – View information about a GitLab release."
---

<p>glab-release-view – View information about a GitLab release.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab release view [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View information about a GitLab release.</p>

<p>Without an explicit tag name argument, shows the latest release in the project.</p>

 <h2>OPTIONS</h2>
<p><b>-w</b>, <b>--web</b>[=false] 	Open the release in the browser.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># View the latest release of a GitLab repository
$ glab release view
# View a release with specified tag name
$ glab release view v1.0.1
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-release(1)</b></p>
