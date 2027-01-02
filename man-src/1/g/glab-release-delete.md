---
title: "glab-release-delete(1)"
name: "glab-release-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-release-delete/"
description: "glab-release-delete – Delete a GitLab release."
---

<p>glab-release-delete – Delete a GitLab release.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab release delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete release assets to GitLab release. Requires the Maintainer role or higher.</p>

<p>Deleting a release does not delete the associated tag, unless you specify <b>--with-tag</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-t</b>, <b>--with-tag</b>[=false] 	Delete the associated tag.</p>

<p><b>-y</b>, <b>--yes</b>[=false] 	Skip the confirmation prompt.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Delete a release (with a confirmation prompt)
$ glab release delete v1.1.0'
# Skip the confirmation prompt and force delete
$ glab release delete v1.0.1 -y
# Delete release and associated tag
$ glab release delete v1.0.1 --with-tag
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-release(1)</b></p>
