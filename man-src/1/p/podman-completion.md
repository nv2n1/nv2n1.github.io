---
title: "podman-completion(1)"
name: "podman-completion"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-completion/"
description: "podman-completion – Generate shell completion scripts"
---

<p>podman-completion – Generate shell completion scripts</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman completion [options] bash | zsh | fish | powershell</code></pre><h2>DESCRIPTION</h2>
<p><b>podman completion</b> generates shell completion scripts for a variety of shells. Supported shells are <i>bash</i>, <i>zsh</i>, <i>fish</i> and <i>powershell</i>.</p>

<p>These script are used by the shell to provide suggestions and complete commands when the command is typed and <b>[TAB]</b> is pressed.</p>

<p>Usually these scripts are automatically installed via the package manager.</p>
 <h2>OPTIONS</h2> <h3><b>--file</b>, <b>-f</b>=<i>file</i></h3>
<p>Write the generated output to a file.</p>
 <h3><b>--no-desc</b></h3>
<p>Do not provide description in the completions. <br/> The default is <b>false</b>.</p>
 <h2>Installation</h2> <h3>BASH</h3>
<p><b>bash-completion</b> has to be installed on the system.</p>

<p>To load the completion script into the current session run:</p>

<pre>source &lt;(podman completion bash)
</pre>

<p>To make it available for all bash sessions run:</p>

<pre>podman completion -f /etc/bash_completion.d/podman bash
</pre>
 <h3>ZSH</h3>
<p>Shell completion needs to be already enabled in the environment. The following can be executed:</p>

<pre>echo &quot;autoload -U compinit; compinit&quot; &gt;&gt; ~/.zshrc
</pre>

<p>To make it available for all zsh sessions run:</p>

<pre>podman completion -f &quot;${fpath[1]}/_podman&quot; zsh
</pre>

<p>Once the shell is reloaded the auto-completion works.</p>
 <h3>FISH</h3>
<p>To load the completion script into the current session run:</p>

<pre>podman completion fish | source
</pre>

<p>To make it available for all fish sessions run:</p>

<pre>podman completion -f ~/.config/fish/completions/podman.fish fish
</pre>
 <h3>POWERSHELL</h3>
<p>To load the completion script into the current session run:</p>

<pre>podman.exe completion powershell | Out-String | Invoke-Expression
</pre>

<p>To make it available in all powershell sessions that a user has, write the completion output to a file and source that to the user's powershell profile. More information about profiles is available with <b>Get-Help about_Profiles</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b><a href="/docs/linux/man/1-zsh/">zsh</a>(1)</b>, <b><a href="/docs/linux/man/1-fish/">fish</a>(1)</b>, <b>powershell(1)</b></p>
