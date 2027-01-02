---
title: "glab-completion(1)"
name: "glab-completion"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-completion/"
description: "glab-completion – Generate shell completion scripts."
---

<p>glab-completion – Generate shell completion scripts.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab completion [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command outputs code meant to be saved to a file, or immediately evaluated by an interactive shell. To load completions:</p>
 <h3>Bash</h3>
<p>To load completions in your current shell session:</p>

<pre>source &lt;(glab completion -s bash)
</pre>

<p>To load completions for every new session, run this command one time:</p>
 <h3>Linux</h3>
<pre>glab completion -s bash &gt; /etc/bash_completion.d/glab
</pre>
 <h3>macOS</h3>
<pre>glab completion -s bash &gt; /usr/local/etc/bash_completion.d/glab
</pre>
 <h3>Zsh</h3>
<p>If shell completion is not already enabled in your environment you must enable it. Run this command one time:</p>

<pre>echo &quot;autoload -U compinit; compinit&quot; &gt;&gt; ~/.zshrc
</pre>

<p>To load completions in your current shell session:</p>

<pre>source &lt;(glab completion -s zsh); compdef _glab glab
</pre>

<p>To load completions for every new session, run this command one time:</p>
 <h3>Linux</h3>
<pre>glab completion -s zsh &gt; &quot;${fpath[1]}/_glab&quot;
</pre>
 <h3>macOS</h3>
<p>For older versions of macOS, you might need this command:</p>

<pre>glab completion -s zsh &gt; /usr/local/share/zsh/site-functions/_glab
</pre>

<p>The Homebrew version of glab should install completions automatically.</p>
 <h3>fish</h3>
<p>To load completions in your current shell session:</p>

<pre>glab completion -s fish | source
</pre>

<p>To load completions for every new session, run this command one time:</p>

<pre>glab completion -s fish &gt; ~/.config/fish/completions/glab.fish
</pre>
 <h3>PowerShell</h3>
<p>To load completions in your current shell session:</p>

<pre>glab completion -s powershell | Out-String | Invoke-Expression
</pre>

<p>To load completions for every new session, add the output of the above command to your PowerShell profile.</p>

<p>When installing glab through a package manager, however, you might not need more shell configuration to support completions. For Homebrew, see brew shell completion ⟨https://docs.brew.sh/Shell-Completion⟩</p>

 <h2>OPTIONS</h2>
<p><b>--no-desc</b>[=false] 	Do not include shell completion description.</p>

<p><b>-s</b>, <b>--shell</b>=&quot;bash&quot; 	Shell type: bash, zsh, fish, powershell.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b></p>
