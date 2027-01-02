---
title: "glab-ssh-key-add(1)"
name: "glab-ssh-key-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ssh-key-add/"
description: "glab-ssh-key-add – Add an SSH key to your GitLab account."
---

<p>glab-ssh-key-add – Add an SSH key to your GitLab account.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ssh-key add [key-file] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new SSH key owned by the currently authenticated user.</p>

<p>Requires the '--title' flag.</p>

 <h2>OPTIONS</h2>
<p><b>-e</b>, <b>--expires-at</b>=&quot;&quot; 	The expiration date of the SSH key. Uses ISO 8601 format: YYYY-MM-DDTHH:MM:SSZ.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	New SSH key's title.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Read ssh key from stdin and upload.
$ glab ssh-key add -t &quot;my title&quot;
# Read ssh key from specified key file and upload.
$ glab ssh-key add ~/.ssh/id_ed25519.pub -t &quot;my title&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ssh-key(1)</b></p>
