---
title: "glab-ssh-key-get(1)"
name: "glab-ssh-key-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ssh-key-get/"
description: "glab-ssh-key-get – Returns a single SSH key specified by the ID."
---

<p>glab-ssh-key-get – Returns a single SSH key specified by the ID.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ssh-key get [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Returns a single SSH key specified by the ID.</p>

 <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=20 	Number of items to list per page.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Get ssh key with ID as argument
$ glab ssh-key get 7750633
# Interactive
$ glab ssh-key get
# Interactive, with pagination
$ glab ssh-key get -P 50 -p 2
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ssh-key(1)</b></p>
