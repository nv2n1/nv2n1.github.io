---
title: "glab-repo-contributors(1)"
name: "glab-repo-contributors"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-contributors/"
description: "glab-repo-contributors – Get repository contributors list."
---

<p>glab-repo-contributors – Get repository contributors list.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo contributors [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get repository contributors list.</p>

 <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--order</b>=&quot;commits&quot; 	Return contributors ordered by name, email, or commits (orders by commit date) fields.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-s</b>, <b>--sort</b>=&quot;&quot; 	Return contributors. Sort options: asc, desc.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab repo contributors
# Supports overriding the repository.
$ glab repo contributors -R gitlab-com/www-gitlab-com
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
