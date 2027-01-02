---
title: "slinkwatch-completion-fish(1)"
name: "slinkwatch-completion-fish"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slinkwatch-completion-fish/"
description: "slinkwatch-completion-fish – Generate the autocompletion script for fish"
---

<p>slinkwatch-completion-fish – Generate the autocompletion script for fish</p>

 <h2>SYNOPSIS</h2>
<pre><code>slinkwatch completion fish [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Generate the autocompletion script for the fish shell.</p>

<p>To load completions in your current shell session:</p>

<pre>slinkwatch completion fish | source
</pre>

<p>To load completions for every new session, execute once:</p>

<pre>slinkwatch completion fish &gt; ~/.config/fish/completions/slinkwatch.fish
</pre>

<p>You will need to start a new shell for this setup to take effect.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for fish</p>

<p><b>--no-descriptions</b>[=false] 	disable completion descriptions</p>

 <h2>SEE ALSO</h2>
<p><b>slinkwatch-completion(1)</b></p>
