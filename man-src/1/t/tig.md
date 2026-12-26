---

title: "tig(1)"
name: "tig"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tig/"
description: "tig – text-mode interface for Git"
---

<p>tig – text-mode interface for Git</p> <h2>SYNOPSIS</h2>
<pre><code>tig        [options] [revisions] [--] [paths]
tig log    [options] [revisions] [--] [paths]
tig show   [options] [revisions] [--] [paths]
tig reflog [options] [revisions]
tig blame  [options] [rev] [--] path
tig grep   [options] [pattern]
tig refs   [options]
tig stash  [options]
tig status
tig &lt;      [Git command output]</code></pre><h2>DESCRIPTION</h2>
<p>Tig is an ncurses-based text-mode interface for <a href="/docs/linux/man/1-git/">git</a>(1). It functions mainly as a Git repository browser, but can also assist in staging changes for commit at chunk level and act as a pager for output from various Git commands.</p> <h2>OPTIONS</h2>
<p>Command line options recognized by Tig include all valid <a href="/docs/linux/man/1-git-log/">git-log</a>(1) and <a href="/docs/linux/man/1-git-diff/">git-diff</a>(1) options, as well as the following subcommands and Tig-specific options. The first command line parameter not starting with &quot;-&quot; is interpreted as being either a revision specification or a path and will end the option parsing. All additional options will be passed to the underlying Git command.</p>
<p>Note that this means that any arguments to options should be specified together. For example, run tig -Sfoo instead of tig -S foo, and tig --grep=foo instead of tig --grep foo, otherwise foo will be interpreted as a revision rather than an argument.</p>
<p>show</p>
<p>Open diff view using the given <a href="/docs/linux/man/1-git-show/">git-show</a>(1) options.</p>
<p>blame</p>
<p>Show given file annotated by commits. Takes zero or more <a href="/docs/linux/man/1-git-blame/">git-blame</a>(1) options. Optionally limited from given revision.</p>
<p>status</p>
<p>Start up in status view.</p>
<p>log</p>
<p>Start up in log view, displaying <a href="/docs/linux/man/1-git-log/">git-log</a>(1) output.</p>
<p>reflog</p>
<p>Start up in reflog view.</p>
<p>refs</p>
<p>Start up in refs view. All refs are displayed unless limited by using one of the <i>--branches</i>, <i>--remotes</i>, or <i>--tags</i> parameters.</p>
<p>stash</p>
<p>Start up in stash view.</p>
<p>grep</p>
<p>Open the grep view. Supports the same options as <a href="/docs/linux/man/1-git-grep/">git-grep</a>(1).</p>
<p>+&lt;number&gt;</p>
<p>Show the first view with line &lt;number&gt; visible and selected.</p>
<p>-v, --version</p>
<p>Show version and exit.</p>
<p>-h, --help</p>
<p>Show help message and exit.</p>
<p>-C &lt;path&gt;</p>
<p>Run as if Tig was started in &lt;path&gt; instead of the current working directory.</p> <h2>PAGER MODE</h2>
<p>Tig enters pager mode when input is provided via stdin and supports the following subcommands and options:</p>

<p>•When the <i>show</i> subcommand is specified and the <i>--stdin</i> option is given, stdin is assumed to be a list of commit IDs and will be forwarded to the diff view’s underlying <a href="/docs/linux/man/1-git-show/">git-show</a>(1) command. For example:</p>
 <pre>$ git rev-list --author=vivien HEAD | tig show --stdin</pre> 

<p>•When <i>--stdin</i> is given, stdin is assumed to be a list of commit IDs and will be forwarded to the main view’s underlying <a href="/docs/linux/man/1-git-log/">git-log</a>(1) command. For example:</p>
 <pre>$ tig --no-walk --stdin &lt; cherry-picks.txt</pre> 

<p>•When <i>--pretty=raw</i> is given, stdin is assumed to be a &quot;pretty=raw&quot; formatted output similar to that of <a href="/docs/linux/man/1-git-log/">git-log</a>(1). For example:</p>
 <pre>$ git reflog --pretty=raw | tig --pretty=raw</pre> 
<p>When no subcommands nor options are given, the pager view will be used for displaying the Git command input given on stdin. The pager view assumes the input is either from <a href="/docs/linux/man/1-git-log/">git-log</a>(1) or <a href="/docs/linux/man/1-git-diff/">git-diff</a>(1) and will highlight it similar to the log and diff views. For example:</p>
 <pre>$ git log -Schange -p --raw | tig</pre>  <h2>EXAMPLES</h2>
<p>Display the list of commits for the current branch:</p>
 <pre>$ tig</pre> 
<p>Display commits from one or more branches:</p>
 <pre>$ tig test master</pre> 
<p>Pretend as if all the refs in refs/ are listed on the command line:</p>
 <pre>$ tig --all</pre> 
<p>Display differences between two branches:</p>
 <pre>$ tig test..master</pre> 
<p>Display changes for sub-module versions:</p>
 <pre>$ tig --submodule</pre> 
<p>Display changes for a single file:</p>
 <pre>$ tig -- README</pre> 
<p>Display contents of the README file in a specific revision:</p>
 <pre>$ tig show tig-0.8:README</pre> 
<p>Display revisions between two dates for a specific file:</p>
 <pre>$ tig --after=&quot;2004-01-01&quot; --before=&quot;2006-05-16&quot; -- README</pre> 
<p>Blame file with copy detection enabled:</p>
 <pre>$ tig blame -C README</pre> 
<p>Display the list of stashes:</p>
 <pre>$ tig stash</pre> 
<p>Grep all files for lines containing DEFINE_ENUM:</p>
 <pre>$ tig grep -p DEFINE_ENUM</pre> 
<p>Show references (branches, remotes and tags):</p>
 <pre>$ tig refs</pre> 
<p>Use word diff in the diff view:</p>
 <pre>$ tig --word-diff=plain</pre>  <h2>ENVIRONMENT VARIABLES</h2>
<p>In addition to environment variables used by Git (e.g. GIT_DIR), Tig defines the ones below. The command related environment variables have access to the internal state of Tig via replacement variables, such as %(commit) and %(blob). See <b><a href="/docs/linux/man/5-tigrc/">tigrc</a></b>(5) for a full list.</p>
<p>TIGRC_USER</p>
<p>Path of the user configuration file (defaults to ~/.tigrc or $XDG_CONFIG_HOME/tig/config).</p>
<p>TIGRC_SYSTEM</p>
<p>Path of the system wide configuration file (defaults to {sysconfdir}/tigrc). Define to empty string to use built-in configuration.</p>
<p>TIG_LS_REMOTE</p>
<p>Command for retrieving all repository references. The command should output data in the same format as <a href="/docs/linux/man/1-git-ls-remote/">git-ls-remote</a>(1).</p>
<p>TIG_DIFF_OPTS</p>
<p>The diff options to use in the diff view. The diff view uses <a href="/docs/linux/man/1-git-show/">git-show</a>(1) for formatting and always passes --patch-with-stat. You may also set the diff-options setting in the configuration file.</p>
<p>TIG_TRACE</p>
<p>Path for trace file where information about Git commands are logged.</p>
<p>TIG_SCRIPT</p>
<p>Path to script that should be executed automatically on startup. If this environment variable is defined to the empty string, the script is read from stdin. The script is interpreted line-by-line and can contain prompt commands and key mappings. Note that the <i>&lt;</i> character must be encoded as <i>&lt;LT&gt;</i> within the script.</p> <pre>E.g. TIG_SCRIPT=&lt;(echo :set main-view-commit-title-graph = no) tig</pre> <p>TIG_NO_DISPLAY</p>
<p>Open Tig without rendering anything to the terminal. This force Ncurses to write to /dev/null. The main use is for automated testing of Tig.</p>
<p>TIG_EDITOR</p>
<p>The editor command to use when visiting files. This environment variable overrides (in order of precedence) <i>$GIT_EDITOR</i>, <i>core.editor</i> configuration, <i>$VISUAL</i> and <i>$EDITOR</i>, so it allows to use a different editor from the one Git uses. The value is meant to be interpreted by the shell when it is used.</p> <h2>FILES</h2>
<p><i>$XDG_CONFIG_HOME/tig/config</i>, <i>~/.config/tig/config</i>, <i>~/.tigrc</i></p>
<p>The Tig user configuration file is loaded in the following way. If $XDG_CONFIG_HOME is set, read user configuration from $XDG_CONFIG_HOME/tig/config. If $XDG_CONFIG_HOME is empty or undefined, read user configuration from ~/.config/tig/config if it exists and fall back to ~/.tigrc if it does not exist. See <b><a href="/docs/linux/man/5-tigrc/">tigrc</a></b>(5) for examples.</p>
<p><i>/etc/tigrc</i></p>
<p>System wide configuration file.</p>
<p><i>$GIT_DIR/config</i>, <i>~/.gitconfig</i>, <i>/etc/gitconfig</i></p>
<p>Git configuration files. Read on start-up with the help of <a href="/docs/linux/man/1-git-config/">git-config</a>(1).</p>
<p><i>$XDG_DATA_HOME/tig/history</i>, <i>~/.local/share/tig/history</i>, <i>~/.tig_history</i></p>
<p>When compiled with readline support, Tig writes a persistent command and search history. The location of the history file is determined in the following way. If $XDG_DATA_HOME is set and $XDG_DATA_HOME/ exists, create $XDG_DATA_HOME/tig/ if needed and store history to $XDG_DATA_HOME/tig/history. If $XDG_DATA_HOME is empty or undefined, store history to ~/.local/share/tig/history if the directory ~/.local/share/tig/ exists, and fall back to ~/.tig_history if it does not exist.</p> <h2>BUGS</h2>
<p>Please visit Tig’s <b>home page</b>[1] for information about new releases and how to report bugs or feature request.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2026 Jonas Fonseca &lt;<b>jonas.fonseca@gmail.com</b>[2]&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-tigrc/">tigrc</a></b>(5), <b><a href="/docs/linux/man/7-tigmanual/">tigmanual</a></b>(7), git(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>home page</dd>
</dl>
<p>https://github.com/jonas/tig</p>
<dl> 
<dt> 2.</dt> 
<dd>jonas.fonseca@gmail.com</dd>
</dl>
<p>mailto:jonas.fonseca@gmail.com</p>
