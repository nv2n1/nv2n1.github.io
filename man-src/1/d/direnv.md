---
title: "direnv(1)"
name: "direnv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-direnv/"
description: "direnv – unclutter your .profile"
---

<p>direnv – unclutter your .profile</p>
 <h2>SYNOPSIS</h2>
<pre><code>direnv command ...</code></pre><h2>DESCRIPTION</h2>
<p><b>direnv</b> is an environment variable manager for your shell. It knows how to hook into bash, zsh and fish shell to load or unload environment variables depending on your current directory. This allows you to have project-specific environment variables and not clutter the &quot;~/.profile&quot; file.</p>

<p>Before each prompt it checks for the existence of an <b>.envrc</b> file in the current and parent directories. If the file exists, it is loaded into a bash sub-shell and all exported variables are then captured by direnv and then made available to your current shell, while unset variables are removed.</p>

<p>Because direnv is compiled into a single static executable it is fast enough to be unnoticeable on each prompt. It is also language agnostic and can be used to build solutions similar to rbenv, pyenv, phpenv, ...</p>
 <h2>EXAMPLE</h2>
<pre>$ cd ~/my_project
$ echo ${FOO-nope}
nope
$ echo export FOO=foo &gt; .envrc
\.envrc is not allowed
$ direnv allow .
direnv: reloading
direnv: loading .envrc
direnv export: +FOO
$ echo ${FOO-nope}
foo
$ cd ..
direnv: unloading
direnv export: ~PATH
$ echo ${FOO-nope}
nope
</pre>
 <h2>SETUP</h2>
<p>For direnv to work properly it needs to be hooked into the shell. Each shell has its own extension mechanism:</p>
 <h3>BASH</h3>
<p>Add the following line at the end of the <b>~/.bashrc</b> file:</p>

<pre>eval &quot;$(direnv hook bash)&quot;
</pre>

<p>Make sure it appears even after rvm, git-prompt and other shell extensions that manipulate the prompt.</p>
 <h3>ZSH</h3>
<p>Add the following line at the end of the <b>~/.zshrc</b> file:</p>

<pre>eval &quot;$(direnv hook zsh)&quot;
</pre>
 <h3>FISH</h3>
<p>Add the following line at the end of the <b>$XDG_CONFIG_HOME/fish/config.fish</b> file:</p>

<pre>direnv hook fish | source
</pre>

<p>Fish supports 3 modes you can set with the global environment variable <b>direnv_fish_mode</b>:</p>

<pre>set -g direnv_fish_mode eval_on_arrow    # trigger direnv at prompt, and on every arrow-based directory change (default)
set -g direnv_fish_mode eval_after_arrow # trigger direnv at prompt, and only after arrow-based directory changes before executing command
set -g direnv_fish_mode disable_arrow    # trigger direnv at prompt only, this is similar functionality to the original behavior
</pre>
 <h3>TCSH</h3>
<p>Add the following line at the end of the <b>~/.cshrc</b> file:</p>

<pre>eval `direnv hook tcsh`
</pre>
 <h3>Elvish</h3>
<p>Run:</p>

<pre>~&gt; mkdir -p ~/.config/elvish/lib
~&gt; direnv hook elvish &gt; ~/.config/elvish/lib/direnv.elv
</pre>

<p>and add the following line to your <b>~/.config/elvish/rc.elv</b> file:</p>

<pre>use direnv
</pre>
 <h3>PowerShell</h3>
<p>Add the following line to your <b>$PROFILE</b>:</p>

<pre>Invoke-Expression &quot;$(direnv hook pwsh)&quot;
</pre>
 <h3>Murex</h3>
<p>Add the following line to your <b>~/.murex_profile</b>:</p>

<pre>direnv hook murex -&gt; source
</pre>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>direnv allow [PATH_TO_RC]</b></dt> 
<dd>Grants direnv permission to load the given .envrc or .env file.  </dd> 
<dt><b>direnv deny [PATH_TO_RC]</b></dt> 
<dd>Revokes the authorization of a given .envrc or .env file.  </dd> 
<dt><b>direnv edit [PATH_TO_RC]</b></dt> 
<dd>Opens PATH_TO_RC or the current .envrc or .env into an $EDITOR and allow the file to be loaded afterwards.  </dd> 
<dt><b>direnv exec DIR COMMAND [...ARGS]</b></dt> 
<dd>Executes a command after loading the first .envrc or .env found in DIR.  </dd> 
<dt><b>direnv export SHELL</b></dt> 
<dd>Loads an .envrc or .env and prints the diff in terms of exports. Supported shells: bash, zsh, fish, tcsh, elvish, pwsh, murex, json, vim, gha (GitHub Actions), gzenv, systemd.  </dd> 
<dt><b>direnv fetchurl &lt;url&gt; [&lt;integrity-hash&gt;]</b></dt> 
<dd>Fetches a given URL into direnv's CAS.  </dd> 
<dt><b>direnv help</b></dt> 
<dd>Shows this help.  </dd> 
<dt><b>direnv hook SHELL</b></dt> 
<dd>Used to setup the shell hook.  </dd> 
<dt><b>direnv prune</b></dt> 
<dd>Removes old allowed files.  </dd> 
<dt><b>direnv reload</b></dt> 
<dd>Triggers an env reload.  </dd> 
<dt><b>direnv status</b></dt> 
<dd>Prints some debug status information.  </dd> 
<dt><b>direnv stdlib</b></dt> 
<dd>Displays the stdlib available in the .envrc execution context.  </dd> 
<dt><b>direnv version</b></dt> 
<dd>Prints the version or checks that direnv is older than VERSION_AT_LEAST.  </dd>
</dl> <h2>USAGE</h2>
<p>In some target folder, create an <b>.envrc</b> file and add some <a href="/docs/linux/man/1-export/">export</a>(1) and <a href="/docs/linux/man/1-unset/">unset</a>(1) directives in it.</p>

<p>On the next prompt you will notice that direnv complains about the <b>.envrc</b> being blocked. This is the security mechanism to avoid loading new files automatically. Otherwise any git repo that you pull, or tar archive that you unpack, would be able to wipe your hard drive once you <b>cd</b> into it.</p>

<p>So here we are pretty sure that it won't do anything bad. Type <b>direnv allow .</b> and watch direnv loading your new environment. Note that <b>direnv edit .</b> is a handy shortcut that opens the file in your $EDITOR and automatically reloads it if the file's modification time has changed.</p>

<p>Now that the environment is loaded you can notice that once you <b>cd</b> out of the directory it automatically gets unloaded. If you <b>cd</b> back into it it's loaded again. That's the base of the mechanism that allows you to build cool things.</p>

<p>Exporting variables by hand is a bit repetitive so direnv provides a set of utility functions that are made available in the context of the <b>.envrc</b> file. Check the direnv-stdlib(1) man page for more details. You can also define your own extensions inside <b>$XDG_CONFIG_HOME/direnv/direnvrc</b> or <b>$XDG_CONFIG_HOME/direnv/lib/*.sh</b> files.</p>

<p>Hopefully this is enough to get you started.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>Defaults to <b>$HOME/.config</b>.  </dd> 
<dt><b>XDG_DATA_HOME</b></dt> 
<dd>Defaults to <b>$HOME/.local/share</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$XDG_CONFIG_HOME/direnv/direnv.toml</b></dt> 
<dd>Direnv configuration. See direnv.toml(1).  </dd> 
<dt><b>$XDG_CONFIG_HOME/direnv/direnvrc</b></dt> 
<dd>Bash code loaded before every <b>.envrc</b>. Good for personal extensions.  </dd> 
<dt><b>$XDG_CONFIG_HOME/direnv/lib/*.sh</b></dt> 
<dd>Bash code loaded before every <b>.envrc</b>. Good for third-party extensions.  </dd> 
<dt><b>$XDG_DATA_HOME/direnv/allow</b></dt> 
<dd>Records which <b>.envrc</b> files have been <b>direnv allow</b>ed.  </dd>
</dl> <h2>CONTRIBUTE</h2>
<p>Bug reports, contributions and forks are welcome.</p>

<p>All bugs or other forms of discussion happen on</p>
<p>⟨http://github.com/direnv/direnv/issues⟩</p>

<p>There is also a wiki available where you can share your usage patterns or other tips and tricks ⟨https://github.com/direnv/direnv/wiki⟩</p>

<p>Or drop by on the #direnv channel on FreeNode ⟨irc://#direnv@FreeNode⟩ to have a chat.</p>
 <h2>COPYRIGHT</h2>
<p>MIT licence - Copyright (C) 2019 @zimbatm and contributors</p>
 <h2>SEE ALSO</h2>
<p>direnv-stdlib(1), direnv.toml(1), direnv-fetchurl(1)</p>
