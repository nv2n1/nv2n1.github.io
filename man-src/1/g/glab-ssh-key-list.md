---
title: "glab-ssh-key-list(1)"
name: "glab-ssh-key-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ssh-key-list/"
description: "glab-ssh-key-list – Get a list of SSH keys for the currently authenticated user."
---

<p>glab-ssh-key-list – Get a list of SSH keys for the currently authenticated user.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ssh-key list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get a list of SSH keys for the currently authenticated user.</p>

 <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>--show-id</b>[=false] 	Shows IDs of SSH keys.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ssh-key list
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ssh-key(1)</b></p>
