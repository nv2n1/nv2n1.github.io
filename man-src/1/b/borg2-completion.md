---
title: "borg2-completion(1)"
name: "borg2-completion"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-completion/"
description: "borg-completion – Output shell completion script for the given shell."
---

<p>borg-completion - Output shell completion script for the given shell.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] completion [options] SHELL</code></pre><h2>DESCRIPTION</h2>
<p>This command prints a shell completion script for the given shell.</p>
<p>Please note that for some dynamic completions (like archive IDs), the shell completion script will call borg to query the repository. This will work best if that call can be made without prompting for user input, so you may want to set BORG_REPO and BORG_PASSPHRASE environment variables.</p>
<p>In tcsh, completions for positional arguments are matched by word position, so e.g. an archive name is only completed if no options precede it - one more reason to use BORG_REPO there rather than --repo. Also, options are matched by name only, so --sort-by offers the union of the sort keys valid for list, diff and the commands filtering archives.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>SHELL</b></dt> 
<dd>shell to generate completion for (one of: %(choices)s)</dd>
</dl><h2>EXAMPLES</h2>
<p>To activate completion in your current shell session, evaluate the output of this command. To enable it persistently, add the corresponding line to your shell's startup file.</p> 
<pre># Bash (in ~/.bashrc)
eval &quot;$(borg completion bash)&quot;
# Zsh (in ~/.zshrc)
eval &quot;$(borg completion zsh)&quot;
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
