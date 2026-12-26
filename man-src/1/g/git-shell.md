---

title: "git-shell(1)"
name: "git-shell"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-shell/"
description: "git-shell – Restricted login shell for Git-only SSH access"
---

<p>git-shell – Restricted login shell for Git-only SSH access</p> <h2>SYNOPSIS</h2>
<pre><code>chsh -s $(command -v git-shell) &lt;user&gt;
git clone &lt;user&gt;@localhost:/path/to/repo.git
ssh &lt;user&gt;@localhost</code></pre><h2>DESCRIPTION</h2>
<p>This is a login shell for SSH accounts to provide restricted Git access. It permits execution only of server-side Git commands implementing the pull/push functionality, plus custom commands present in a subdirectory named <b>git-shell-commands</b> in the user’s home directory.</p> <h2>COMMANDS</h2>
<p><i>git shell</i> accepts the following commands after the <b>-c</b> option:</p>
<p><i>git receive-pack &lt;argument&gt;</i>, <i>git upload-pack &lt;argument&gt;</i>, <i>git upload-archive &lt;argument&gt;</i></p>
<p>Call the corresponding server-side command to support the client’s <i>git push</i>, <i>git fetch</i>, or <i>git archive --remote</i> request.</p>
<p><i>cvs server</i></p>
<p>Imitate a CVS server. See <b><a href="/docs/linux/man/1-git-cvsserver/">git-cvsserver</a></b>(1).</p>
<p>If a <b>~/git-shell-commands</b> directory is present, <i>git shell</i> will also handle other, custom commands by running &quot;<b>git-shell-commands/</b><i>&lt;command&gt;</i> <i>&lt;arguments&gt;</i>&quot; from the user’s home directory.</p> <h2>INTERACTIVE USE</h2>
<p>By default, the commands above can be executed only with the <b>-c</b> option; the shell is not interactive.</p>
<p>If a <b>~/git-shell-commands</b> directory is present, <i>git shell</i> can also be run interactively (with no arguments). If a <b>help</b> command is present in the <b>git-shell-commands</b> directory, it is run to provide the user with an overview of allowed actions. Then a &quot;git&gt; &quot; prompt is presented at which one can enter any of the commands from the <b>git-shell-commands</b> directory, or <b>exit</b> to close the connection.</p>
<p>Generally this mode is used as an administrative interface to allow users to list repositories they have access to, create, delete, or rename repositories, or change repository descriptions and permissions.</p>
<p>If a <b>no-interactive-login</b> command exists, then it is run and the interactive shell is aborted.</p> <h2>EXAMPLES</h2>
<p>To disable interactive logins, displaying a greeting instead:</p>
 <pre>$ chsh -s /usr/bin/git-shell
$ mkdir $HOME/git-shell-commands
$ cat &gt;$HOME/git-shell-commands/no-interactive-login &lt;&lt;\EOF
#!/bin/sh
printf '%s\n' &quot;Hi $USER! You've successfully authenticated, but I do not&quot;
printf '%s\n' &quot;provide interactive shell access.&quot;
exit 128
EOF
$ chmod +x $HOME/git-shell-commands/no-interactive-login</pre> 
<p>To enable git-cvsserver access (which should generally have the <b>no-interactive-login</b> example above as a prerequisite, as creating the git-shell-commands directory allows interactive logins):</p>
 <pre>$ cat &gt;$HOME/git-shell-commands/cvs &lt;&lt;\EOF
if ! test $# = 1 &amp;&amp; test &quot;$1&quot; = &quot;server&quot;
then
        echo &gt;&amp;2 &quot;git-cvsserver only handles \&quot;server\&quot;&quot;
        exit 1
fi
exec git cvsserver server
EOF
$ chmod +x $HOME/git-shell-commands/cvs</pre>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <b><a href="/docs/linux/man/1-git-daemon/">git-daemon</a></b>(1), contrib/git-shell-commands/README</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
