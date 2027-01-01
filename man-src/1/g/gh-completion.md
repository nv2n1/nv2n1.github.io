---
title: "gh-completion(1)"
name: "gh-completion"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-completion/"
description: "gh-completion – Generate shell completion scripts"
---

<p>gh-completion – Generate shell completion scripts</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh completion -s &lt;shell&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Generate shell completion scripts for GitHub CLI commands.</p>

<p>When installing GitHub CLI through a package manager, it's possible that no additional shell configuration is necessary to gain completion support. For Homebrew, see ⟨https://docs.brew.sh/Shell-Completion⟩</p>

<p>If you need to set up completions manually, follow the instructions below. The exact config file locations might vary based on your system. Make sure to restart your shell before testing whether completions are working.</p>
 <h3>bash</h3>
<p>First, ensure that you install <b>bash-completion</b> using your package manager.</p>

<p>After, add this to your <b>~/.bash_profile</b>:</p>

<pre>eval &quot;$(gh completion -s bash)&quot;
</pre>
 <h3>zsh</h3>
<p>Generate a <b>_gh</b> completion script and put it somewhere in your <b>$fpath</b>:</p>

<pre>gh completion -s zsh &gt; /usr/local/share/zsh/site-functions/_gh
</pre>

<p>Ensure that the following is present in your <b>~/.zshrc</b>:</p>

<pre>autoload -U compinit
compinit -i
</pre>

<p>Zsh version 5.7 or later is recommended.</p>
 <h3>fish</h3>
<p>Generate a <b>gh.fish</b> completion script:</p>

<pre>gh completion -s fish &gt; ~/.config/fish/completions/gh.fish
</pre>
 <h3>PowerShell</h3>
<p>Open your profile script with:</p>

<pre>mkdir -Path (Split-Path -Parent $profile) -ErrorAction SilentlyContinue
notepad $profile
</pre>

<p>Add the line and save the file:</p>

<pre>Invoke-Expression -Command $(gh completion -s powershell | Out-String)
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--shell</b> <b>&lt;string&gt;</b></dt> 
<dd>Shell type: {bash|zsh|fish|powershell}   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
