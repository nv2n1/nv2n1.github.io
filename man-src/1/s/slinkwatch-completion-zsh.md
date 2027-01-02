---
title: "slinkwatch-completion-zsh(1)"
name: "slinkwatch-completion-zsh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slinkwatch-completion-zsh/"
description: "slinkwatch-completion-zsh – Generate the autocompletion script for zsh"
---

<p>slinkwatch-completion-zsh – Generate the autocompletion script for zsh</p>

 <h2>SYNOPSIS</h2>
<pre><code>slinkwatch completion zsh [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Generate the autocompletion script for the zsh shell.</p>

<p>If shell completion is not already enabled in your environment you will need to enable it. You can execute the following once:</p>

<pre>echo &quot;autoload -U compinit; compinit&quot; &gt;&gt; ~/.zshrc
</pre>

<p>To load completions in your current shell session:</p>

<pre>source &lt;(slinkwatch completion zsh)
</pre>

<p>To load completions for every new session, execute once:</p>
 <h3>Linux:</h3>
<pre>slinkwatch completion zsh &gt; &quot;${fpath[1]}/_slinkwatch&quot;
</pre>
 <h3>macOS:</h3>
<pre>slinkwatch completion zsh &gt; $(brew --prefix)/share/zsh/site-functions/_slinkwatch
</pre>

<p>You will need to start a new shell for this setup to take effect.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for zsh</p>

<p><b>--no-descriptions</b>[=false] 	disable completion descriptions</p>

 <h2>SEE ALSO</h2>
<p><b>slinkwatch-completion(1)</b></p>
