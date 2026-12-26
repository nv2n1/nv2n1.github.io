---

title: "git-var(1)"
name: "git-var"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-var/"
description: "git-var – Show a Git logical variable"
---

<p>git-var – Show a Git logical variable</p> <h2>SYNOPSIS</h2>
<pre><code>git var (-l | &lt;variable&gt;)</code></pre><h2>DESCRIPTION</h2>
<p>Prints a Git logical variable. Exits with code 1 if the variable has no value.</p> <h2>OPTIONS</h2>
<p><b>-l</b></p>
<p>Display the logical variables. In addition, all the variables of the Git configuration file .git/config are listed as well. (However, the configuration variables listing functionality is deprecated in favor of <b>git</b> <b>config</b> <b>list</b>.)</p> <h2>EXAMPLES</h2> <pre>$ git var GIT_AUTHOR_IDENT
Eric W. Biederman &lt;ebiederm@lnxi.com&gt; 1121223278 -0600</pre> <h2>VARIABLES</h2>
<p><b>GIT_AUTHOR_IDENT</b></p>
<p>The author of a piece of code.</p>
<p><b>GIT_COMMITTER_IDENT</b></p>
<p>The person who put a piece of code into Git.</p>
<p><b>GIT_EDITOR</b></p>
<p>Text editor for use by Git commands. The value is meant to be interpreted by the shell when it is used. Examples: <b>~/bin/vi</b>, <b>$SOME_ENVIRONMENT_VARIABLE</b>, &quot;C:\Program <b>Files\Vim\gvim.exe</b>&quot; <b>--nofork</b>. The order of preference is <b>$GIT_EDITOR</b>, then <b>core.editor</b> configuration value, then <b>$VISUAL</b>, then <b>$EDITOR</b>, and then the default chosen at compile time, which is usually <i>vi</i>. The build you are using chose <i>editor</i> as the default.</p>
<p><b>GIT_SEQUENCE_EDITOR</b></p>
<p>Text editor used to edit the <i>todo</i> file while running <b>git</b> <b>rebase</b> <b>-i</b>. Like <b>GIT_EDITOR</b>, the value is meant to be interpreted by the shell when it is used. The order of preference is <b>$GIT_SEQUENCE_EDITOR</b>, then <b>sequence.editor</b> configuration value, and then the value of <b>git</b> <b>var</b> <b>GIT_EDITOR</b>.</p>
<p><b>GIT_PAGER</b></p>
<p>Text viewer for use by Git commands (e.g., <i>less</i>). The value is meant to be interpreted by the shell. The order of preference is <b>$GIT_PAGER</b>, then the value of <b>core.pager</b> configuration, then <b>$PAGER</b>, and then the default chosen at compile time (usually <b>less</b>). The build you are using chose <i>pager</i> as the default.</p>
<p><b>GIT_DEFAULT_BRANCH</b></p>
<p>The name of the first branch created in newly initialized repositories.</p>
<p><b>GIT_SHELL_PATH</b></p>
<p>The path of the binary providing the POSIX shell for commands which use the shell.</p>
<p><b>GIT_ATTR_SYSTEM</b></p>
<p>The path to the system <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) file, if one is enabled.</p>
<p><b>GIT_ATTR_GLOBAL</b></p>
<p>The path to the global (per-user) <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) file.</p>
<p><b>GIT_CONFIG_SYSTEM</b></p>
<p>The path to the system configuration file, if one is enabled.</p>
<p><b>GIT_CONFIG_GLOBAL</b></p>
<p>The path to the global (per-user) configuration files, if any.</p>
<p>Most path values contain only one value. However, some can contain multiple values, which are separated by newlines, and are listed in order from highest to lowest priority. Callers should be prepared for any such path value to contain multiple items.</p>
<p>Note that paths are printed even if they do not exist, but not if they are disabled by other environment variables.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-commit-tree/">git-commit-tree</a></b>(1) <b><a href="/docs/linux/man/1-git-tag/">git-tag</a></b>(1) <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
