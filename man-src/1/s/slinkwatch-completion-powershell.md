---
title: "slinkwatch-completion-powershell(1)"
name: "slinkwatch-completion-powershell"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slinkwatch-completion-powershell/"
description: "slinkwatch-completion-powershell – Generate the autocompletion script for powershell"
---

<p>slinkwatch-completion-powershell – Generate the autocompletion script for powershell</p>

 <h2>SYNOPSIS</h2>
<pre><code>slinkwatch completion powershell [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Generate the autocompletion script for powershell.</p>

<p>To load completions in your current shell session:</p>

<pre>slinkwatch completion powershell | Out-String | Invoke-Expression
</pre>

<p>To load completions for every new session, add the output of the above command to your powershell profile.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for powershell</p>

<p><b>--no-descriptions</b>[=false] 	disable completion descriptions</p>

 <h2>SEE ALSO</h2>
<p><b>slinkwatch-completion(1)</b></p>
