---
title: "glab-release-download(1)"
name: "glab-release-download"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-release-download/"
description: "glab-release-download – Download asset files from a GitLab release."
---

<p>glab-release-download – Download asset files from a GitLab release.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab release download [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Download asset files from a GitLab release.</p>

<p>If no tag is specified, downloads assets from the latest release. To specify a file name to download from the release assets, use <b>--asset-name</b>. <b>--asset-name</b> flag accepts glob patterns.</p>

 <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--asset-name</b>=[] 	Download only assets that match the name or a glob pattern.</p>

<p><b>-D</b>, <b>--dir</b>=&quot;.&quot; 	Directory to download the release assets to.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Download all assets from the latest release
$ glab release download
# Download all assets from the specified release tag
$ glab release download v1.1.0
# Download assets with names matching the glob pattern
$ glab release download v1.10.1 --asset-name=&quot;*.tar.gz&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-release(1)</b></p>
