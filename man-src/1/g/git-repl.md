---

title: "git-repl(1)"
name: "git-repl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-repl/"
description: "git-repl – git read-eval-print-loop"
---

<p><b>git-repl</b> - git read-eval-print-loop</p> <h2>SYNOPSIS</h2>
<p>git-repl</p><p>git-repl [command...]</p><h2>DESCRIPTION</h2>
<p>Git read-eval-print-loop. Lets you run <b>git</b> commands without typing 'git'.</p>
<p>Commands can be prefixed with an exclamation mark (!) to be interpreted as a regular shell command.</p>
<p>Any arguments to git repl will be taken collectively as the first command to execute in the repl.</p>
<p>Type <b>exit</b>, <b>quit</b>, or <b>q</b> to end the repl session. Ctrl-D and Ctrl-C will also work.</p> <h2>COMMANDS</h2>
<p>&lt;command&gt;</p>
<p>Interpreted as <b>git &lt;command&gt;</b>.</p>
<p>!&lt;command&gt;</p>
<p>Interpreted as <b>&lt;command&gt;</b> (not through <b>git</b>).</p>
<p>ls</p>
<p>Equivalent of 'git ls-files'.</p>
<p>exit|quit|q</p>
<p>Ends the repl session.</p> <h2>CONFIGURATION</h2>
<p>Commands entered in a repl session will be saved to a history file and be available in future sessions, similar to a shell or programming language repl. By default, the global history file is at <b>~/.local/state/git_extras_repl_history</b>. You can specify that your projects each have their own independent history file. This file will be saved in .git_repl_history at the top level of the repo, and will need to be added to the repo or global .gitignore.</p>
<dl> 
 
<dd> <pre>  # remove the --global flag to configure only an individual project to have its own history file
  git config --global git-extras.repl.use-local-history &quot;true&quot;</pre> </dd> 
 

</dl>
<p>You can specify a default command to run when hitting enter:</p>
<p><b>git config --global git-extras.repl.on-enter-command &quot;git status -sb&quot;</b></p>
<p>You can configure which character is used at the end of the prompt (default <b>&gt;</b>):</p>
<p><b>git config --global git-extras.repl.prompt-character &quot;±&quot;</b></p>
<p>You can specify the prefix for the prompt (default <b>git</b>): <b>git config --global git-extras.repl.prefix &quot;&quot;</b></p>
<p>You can have the name of the current git repo shown in the prompt (default <b>false</b>):</p>
<p><b>git config --global git-extras.repl.show-project-name &quot;true&quot;</b></p> <h2>EXAMPLES</h2>
<pre>$ git repl
git version 2.34.1
git-extras version 7.3.0
Type 'ls' to ls files below current directory; '!command' to execute any command or just 'subcommand' to execute any git subcommand; 'quit', 'exit', 'q', ^D, or ^C to exit the git repl.
git (master)&gt; ls-files
History.md
Makefile
Readme.md
bin/git-changelog
bin/git-count
bin/git-delete-branch
bin/git-delete-tag
bin/git-ignore
bin/git-release
git (master)&gt; !echo Straight from the shell!
Straight from the shell!
git (master)&gt; quit</pre> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt;. Updated by Wyatt S Carpenter to add display of the previous command's exit status, 'q', and the ability to pass in the initial command as arguments.</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
