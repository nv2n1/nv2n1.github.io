---
title: "slinkwatch-completion-bash(1)"
name: "slinkwatch-completion-bash"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slinkwatch-completion-bash/"
description: "slinkwatch-completion-bash – Generate the autocompletion script for bash"
---

<p>slinkwatch-completion-bash – Generate the autocompletion script for bash</p>

 <h2>SYNOPSIS</h2>
<pre><code>slinkwatch completion bash</code></pre><h2>DESCRIPTION</h2>
<p>Generate the autocompletion script for the bash shell.</p>

<p>This script depends on the 'bash-completion' package. If it is not installed already, you can install it via your OS's package manager.</p>

<p>To load completions in your current shell session:</p>

<pre>source &lt;(slinkwatch completion bash)
</pre>

<p>To load completions for every new session, execute once:</p>
 <h3>Linux:</h3>
<pre>slinkwatch completion bash &gt; /etc/bash_completion.d/slinkwatch
</pre>
 <h3>macOS:</h3>
<pre>slinkwatch completion bash &gt; $(brew --prefix)/etc/bash_completion.d/slinkwatch
</pre>

<p>You will need to start a new shell for this setup to take effect.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for bash</p>

<p><b>--no-descriptions</b>[=false] 	disable completion descriptions</p>

 <h2>SEE ALSO</h2>
<p><b>slinkwatch-completion(1)</b></p>
