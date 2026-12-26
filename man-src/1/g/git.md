---

title: "git(1)"
name: "git"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git/"
description: "git – the stupid content tracker"
---

<p>git – the stupid content tracker</p> <h2>SYNOPSIS</h2>
<pre><code>git [-v | --version] [-h | --help] [-C &lt;path&gt;] [-c &lt;name&gt;=&lt;value&gt;]
    [--exec-path[=&lt;path&gt;]] [--html-path] [--man-path] [--info-path]
    [-p | --paginate | -P | --no-pager] [--no-replace-objects] [--no-lazy-fetch]
    [--no-optional-locks] [--no-advice] [--bare] [--git-dir=&lt;path&gt;]
    [--work-tree=&lt;path&gt;] [--namespace=&lt;name&gt;] [--config-env=&lt;name&gt;=&lt;envvar&gt;]
    &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Git is a fast, scalable, distributed revision control system with an unusually rich command set that provides both high-level operations and full access to internals.</p>
<p>See <b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7) to get started, then see <b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7) for a useful minimum set of commands. The <b>Git User’s Manual</b>[1] has a more in-depth introduction.</p>
<p>After you mastered the basic concepts, you can come back to this page to learn what commands Git offers. You can learn more about individual Git commands with &quot;git help command&quot;. <b><a href="/docs/linux/man/7-gitcli/">gitcli</a></b>(7) manual page gives you an overview of the command-line command syntax.</p>
<p>A formatted and hyperlinked copy of the latest Git documentation can be viewed at <b>https://git.github.io/htmldocs/git.html</b> or <b>https://git-scm.com/docs</b>.</p> <h2>OPTIONS</h2>
<p>-v, --version</p>
<p>Prints the Git suite version that the <i>git</i> program came from.</p><p>This option is internally converted to <b>git</b> <b>version</b> ... and accepts the same options as the <b><a href="/docs/linux/man/1-git-version/">git-version</a></b>(1) command. If <b>--help</b> is also given, it takes precedence over <b>--version</b>.</p> <p>-h, --help</p>
<p>Prints the synopsis and a list of the most commonly used commands. If the option <b>--all</b> or <b>-a</b> is given then all available commands are printed. If a Git command is named this option will bring up the manual page for that command.</p><p>Other options are available to control how the manual page is displayed. See <b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1) for more information, because <b>git</b> <b>--help</b> ... is converted internally into <b>git</b> <b>help</b> ....</p> <p>-C &lt;path&gt;</p>
<p>Run as if git was started in <i>&lt;path&gt;</i> instead of the current working directory. When multiple <b>-C</b> options are given, each subsequent non-absolute <b>-C</b> <i>&lt;path&gt;</i> is interpreted relative to the preceding <b>-C</b> <i>&lt;path&gt;</i>. If <i>&lt;path&gt;</i> is present but empty, e.g. <b>-C</b> &quot;&quot;, then the current working directory is left unchanged.</p><p>This option affects options that expect path name like <b>--git-dir</b> and <b>--work-tree</b> in that their interpretations of the path names would be made relative to the working directory caused by the <b>-C</b> option. For example the following invocations are equivalent:</p>
 <pre>git --git-dir=a.git --work-tree=b -C c status
git --git-dir=c/a.git --work-tree=c/b status</pre> <p>-c &lt;name&gt;=&lt;value&gt;</p>
<p>Pass a configuration parameter to the command. The value given will override values from configuration files. The &lt;name&gt; is expected in the same format as listed by <i>git config</i> (subkeys separated by dots).</p><p>Note that omitting the <b>=</b> in <b>git</b> <b>-c</b> <b>foo.bar</b> ... is allowed and sets <b>foo.bar</b> to the boolean true value (just like [<b>foo</b>]<b>bar</b> would in a config file). Including the equals but with an empty value (like <b>git</b> <b>-c</b> <b>foo.bar=</b> ...) sets <b>foo.bar</b> to the empty string which <b>git</b> <b>config</b> <b>--type=bool</b> will convert to <b>false</b>.</p> <p>--config-env=&lt;name&gt;=&lt;envvar&gt;</p>
<p>Like <b>-c</b> <i>&lt;name&gt;</i><b>=</b><i>&lt;value&gt;</i>, give configuration variable <i>&lt;name&gt;</i> a value, where &lt;envvar&gt; is the name of an environment variable from which to retrieve the value. Unlike <b>-c</b> there is no shortcut for directly setting the value to an empty string, instead the environment variable itself must be set to the empty string. It is an error if the <i>&lt;envvar&gt;</i> does not exist in the environment. <i>&lt;envvar&gt;</i> may not contain an equals sign to avoid ambiguity with <i>&lt;name&gt;</i> containing one.</p><p>This is useful for cases where you want to pass transitory configuration options to git, but are doing so on operating systems where other processes might be able to read your command line (e.g. <b>/proc/self/cmdline</b>), but not your environment (e.g. <b>/proc/self/environ</b>). That behavior is the default on Linux, but may not be on your system.</p>
<p>Note that this might add security for variables such as <b>http.extraHeader</b> where the sensitive information is part of the value, but not e.g. <b>url.</b><i>&lt;base&gt;</i><b>.insteadOf</b> where the sensitive information can be part of the key.</p> <p>--exec-path[=&lt;path&gt;]</p>
<p>Path to wherever your core Git programs are installed. This can also be controlled by setting the GIT_EXEC_PATH environment variable. If no path is given, <i>git</i> will print the current setting and then exit.</p>
<p>--html-path</p>
<p>Print the path, without trailing slash, where Git’s HTML documentation is installed and exit.</p>
<p>--man-path</p>
<p>Print the manpath (see <b>man</b>(<b>1</b>)) for the man pages for this version of Git and exit.</p>
<p>--info-path</p>
<p>Print the path where the Info files documenting this version of Git are installed and exit.</p>
<p>-p, --paginate</p>
<p>Pipe all output into <i>less</i> (or if set, $PAGER) if standard output is a terminal. This overrides the <b>pager.</b><i>&lt;cmd&gt;</i> configuration options (see the &quot;Configuration Mechanism&quot; section below).</p>
<p>-P, --no-pager</p>
<p>Do not pipe Git output into a pager.</p>
<p>--git-dir=&lt;path&gt;</p>
<p>Set the path to the repository (&quot;.git&quot; directory). This can also be controlled by setting the <b>GIT_DIR</b> environment variable. It can be an absolute path or relative path to current working directory.</p><p>Specifying the location of the &quot;.git&quot; directory using this option (or <b>GIT_DIR</b> environment variable) turns off the repository discovery that tries to find a directory with &quot;.git&quot; subdirectory (which is how the repository and the top-level of the working tree are discovered), and tells Git that you are at the top level of the working tree. If you are not at the top-level directory of the working tree, you should tell Git where the top-level of the working tree is, with the <b>--work-tree=</b><i>&lt;path&gt;</i> option (or <b>GIT_WORK_TREE</b> environment variable)</p>
<p>If you just want to run git as if it was started in <i>&lt;path&gt;</i> then use <b>git</b> <b>-C</b> <i>&lt;path&gt;</i>.</p> <p>--work-tree=&lt;path&gt;</p>
<p>Set the path to the working tree. It can be an absolute path or a path relative to the current working directory. This can also be controlled by setting the GIT_WORK_TREE environment variable and the core.worktree configuration variable (see core.worktree in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for a more detailed discussion).</p>
<p>--namespace=&lt;path&gt;</p>
<p>Set the Git namespace. See <b><a href="/docs/linux/man/7-gitnamespaces/">gitnamespaces</a></b>(7) for more details. Equivalent to setting the <b>GIT_NAMESPACE</b> environment variable.</p>
<p>--bare</p>
<p>Treat the repository as a bare repository. If GIT_DIR environment is not set, it is set to the current working directory.</p>
<p>--no-replace-objects</p>
<p>Do not use replacement refs to replace Git objects. This is equivalent to exporting the <b>GIT_NO_REPLACE_OBJECTS</b> environment variable with any value. See <b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1) for more information.</p>
<p>--no-lazy-fetch</p>
<p>Do not fetch missing objects from the promisor remote on demand. Useful together with <b>git</b> <b>cat-file</b> <b>-e</b> <i>&lt;object&gt;</i> to see if the object is locally available. This is equivalent to setting the <b>GIT_NO_LAZY_FETCH</b> environment variable to <b>1</b>.</p>
<p>--no-optional-locks</p>
<p>Do not perform optional operations that require locks. This is equivalent to setting the <b>GIT_OPTIONAL_LOCKS</b> to <b>0</b>.</p>
<p>--no-advice</p>
<p>Disable all advice hints from being printed.</p>
<p>--literal-pathspecs</p>
<p>Treat pathspecs literally (i.e. no globbing, no pathspec magic). This is equivalent to setting the <b>GIT_LITERAL_PATHSPECS</b> environment variable to <b>1</b>.</p>
<p>--glob-pathspecs</p>
<p>Add &quot;glob&quot; magic to all pathspec. This is equivalent to setting the <b>GIT_GLOB_PATHSPECS</b> environment variable to <b>1</b>. Disabling globbing on individual pathspecs can be done using pathspec magic &quot;:(literal)&quot;</p>
<p>--noglob-pathspecs</p>
<p>Add &quot;literal&quot; magic to all pathspec. This is equivalent to setting the <b>GIT_NOGLOB_PATHSPECS</b> environment variable to <b>1</b>. Enabling globbing on individual pathspecs can be done using pathspec magic &quot;:(glob)&quot;</p>
<p>--icase-pathspecs</p>
<p>Add &quot;icase&quot; magic to all pathspec. This is equivalent to setting the <b>GIT_ICASE_PATHSPECS</b> environment variable to <b>1</b>.</p>
<p>--list-cmds=&lt;group&gt;[,&lt;group&gt;...]</p>
<p>List commands by group. This is an internal/experimental option and may change or be removed in the future. Supported groups are: builtins, parseopt (builtin commands that use parse-options), deprecated (deprecated builtins), main (all commands in libexec directory), others (all other commands in <b>$PATH</b> that have git- prefix), list-&lt;category&gt; (see categories in command-list.txt), nohelpers (exclude helper commands), alias and config (retrieve command list from config variable completion.commands)</p>
<p>--attr-source=&lt;tree-ish&gt;</p>
<p>Read gitattributes from &lt;tree-ish&gt; instead of the worktree. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5). This is equivalent to setting the <b>GIT_ATTR_SOURCE</b> environment variable.</p> <h2>GIT COMMANDS</h2>
<p>We divide Git into high level (&quot;porcelain&quot;) commands and low level (&quot;plumbing&quot;) commands. For defining command aliases, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) and look for descriptions of <b>alias.*</b>. For installing custom &quot;git&quot; subcommands, see the description for the <i>PATH</i> environment variable in this manual.</p> <h2>HIGH-LEVEL COMMANDS (PORCELAIN)</h2>
<p>We separate the porcelain commands into the main commands and some ancillary user utilities.</p> <h3>Main porcelain commands</h3>
<p><b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1)</p>
<p>Add file contents to the index.</p>
<p><b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1)</p>
<p>Apply a series of patches from a mailbox.</p>
<p><b><a href="/docs/linux/man/1-git-archive/">git-archive</a></b>(1)</p>
<p>Create an archive of files from a named tree.</p>
<p><b>git-backfill</b>(1)</p>
<p>Download missing objects in a partial clone.</p>
<p><b><a href="/docs/linux/man/1-git-bisect/">git-bisect</a></b>(1)</p>
<p>Use binary search to find the commit that introduced a bug.</p>
<p><b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1)</p>
<p>List, create, or delete branches.</p>
<p><b><a href="/docs/linux/man/1-git-bundle/">git-bundle</a></b>(1)</p>
<p>Move objects and refs by archive.</p>
<p><b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1)</p>
<p>Switch branches or restore working tree files.</p>
<p><b><a href="/docs/linux/man/1-git-cherry-pick/">git-cherry-pick</a></b>(1)</p>
<p>Apply the changes introduced by some existing commits.</p>
<p><b><a href="/docs/linux/man/1-git-citool/">git-citool</a></b>(1)</p>
<p>Graphical alternative to git-commit.</p>
<p><b><a href="/docs/linux/man/1-git-clean/">git-clean</a></b>(1)</p>
<p>Remove untracked files from the working tree.</p>
<p><b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1)</p>
<p>Clone a repository into a new directory.</p>
<p><b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1)</p>
<p>Record changes to the repository.</p>
<p><b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1)</p>
<p>Give an object a human readable name based on an available ref.</p>
<p><b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1)</p>
<p>Show changes between commits, commit and working tree, etc.</p>
<p><b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1)</p>
<p>Download objects and refs from another repository.</p>
<p><b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1)</p>
<p>Prepare patches for e-mail submission.</p>
<p><b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1)</p>
<p>Cleanup unnecessary files and optimize the local repository.</p>
<p><b><a href="/docs/linux/man/1-git-grep/">git-grep</a></b>(1)</p>
<p>Print lines matching a pattern.</p>
<p><b><a href="/docs/linux/man/1-git-gui/">git-gui</a></b>(1)</p>
<p>A portable graphical interface to Git.</p>
<p><b>git-history</b>(1)</p>
<p>EXPERIMENTAL: Rewrite history.</p>
<p><b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1)</p>
<p>Create an empty Git repository or reinitialize an existing one.</p>
<p><b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)</p>
<p>Show commit logs.</p>
<p><b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1)</p>
<p>Run tasks to optimize Git repository data.</p>
<p><b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1)</p>
<p>Join two or more development histories together.</p>
<p><b><a href="/docs/linux/man/1-git-mv/">git-mv</a></b>(1)</p>
<p>Move or rename a file, a directory, or a symlink.</p>
<p><b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1)</p>
<p>Add or inspect object notes.</p>
<p><b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1)</p>
<p>Fetch from and integrate with another repository or a local branch.</p>
<p><b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1)</p>
<p>Update remote refs along with associated objects.</p>
<p><b><a href="/docs/linux/man/1-git-range-diff/">git-range-diff</a></b>(1)</p>
<p>Compare two commit ranges (e.g. two versions of a branch).</p>
<p><b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1)</p>
<p>Reapply commits on top of another base tip.</p>
<p><b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1)</p>
<p>Set <b>HEAD</b> or the index to a known state.</p>
<p><b><a href="/docs/linux/man/1-git-restore/">git-restore</a></b>(1)</p>
<p>Restore working tree files.</p>
<p><b><a href="/docs/linux/man/1-git-revert/">git-revert</a></b>(1)</p>
<p>Revert some existing commits.</p>
<p><b><a href="/docs/linux/man/1-git-rm/">git-rm</a></b>(1)</p>
<p>Remove files from the working tree and from the index.</p>
<p><b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1)</p>
<p>Summarize <b>git</b> <b>log</b> output.</p>
<p><b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1)</p>
<p>Show various types of objects.</p>
<p><b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1)</p>
<p>Reduce your working tree to a subset of tracked files.</p>
<p><b><a href="/docs/linux/man/1-git-stash/">git-stash</a></b>(1)</p>
<p>Stash the changes in a dirty working directory away.</p>
<p><b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1)</p>
<p>Show the working tree status.</p>
<p><b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1)</p>
<p>Initialize, update or inspect submodules.</p>
<p><b><a href="/docs/linux/man/1-git-switch/">git-switch</a></b>(1)</p>
<p>Switch branches.</p>
<p><b><a href="/docs/linux/man/1-git-tag/">git-tag</a></b>(1)</p>
<p>Create, list, delete or verify tags.</p>
<p><b><a href="/docs/linux/man/1-git-worktree/">git-worktree</a></b>(1)</p>
<p>Manage multiple working trees.</p>
<p><b><a href="/docs/linux/man/1-gitk/">gitk</a></b>(1)</p>
<p>The Git repository browser.</p>
<p><b>scalar</b>(1)</p>
<p>A tool for managing large Git repositories.</p> <h3>Ancillary Commands</h3>
<p>Manipulators:</p>
<p><b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p>
<p>Get and set repository or global options.</p>
<p><b><a href="/docs/linux/man/1-git-fast-export/">git-fast-export</a></b>(1)</p>
<p>Git data exporter.</p>
<p><b><a href="/docs/linux/man/1-git-fast-import/">git-fast-import</a></b>(1)</p>
<p>Backend for fast Git data importers.</p>
<p><b><a href="/docs/linux/man/1-git-filter-branch/">git-filter-branch</a></b>(1)</p>
<p>Rewrite branches.</p>
<p><b><a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a></b>(1)</p>
<p>Run merge conflict resolution tools to resolve merge conflicts.</p>
<p><b><a href="/docs/linux/man/1-git-pack-refs/">git-pack-refs</a></b>(1)</p>
<p>Pack heads and tags for efficient repository access.</p>
<p><b><a href="/docs/linux/man/1-git-prune/">git-prune</a></b>(1)</p>
<p>Prune all unreachable objects from the object database.</p>
<p><b><a href="/docs/linux/man/1-git-reflog/">git-reflog</a></b>(1)</p>
<p>Manage reflog information.</p>
<p><b>git-refs</b>(1)</p>
<p>Low-level access to refs.</p>
<p><b><a href="/docs/linux/man/1-git-remote/">git-remote</a></b>(1)</p>
<p>Manage set of tracked repositories.</p>
<p><b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1)</p>
<p>Pack unpacked objects in a repository.</p>
<p><b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1)</p>
<p>Create, list, delete refs to replace objects.</p>
<p>Interrogators:</p>
<p><b><a href="/docs/linux/man/1-git-annotate/">git-annotate</a></b>(1)</p>
<p>Annotate file lines with commit information.</p>
<p><b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1)</p>
<p>Show what revision and author last modified each line of a file.</p>
<p><b><a href="/docs/linux/man/1-git-bugreport/">git-bugreport</a></b>(1)</p>
<p>Collect information for user to file a bug report.</p>
<p><b><a href="/docs/linux/man/1-git-count-objects/">git-count-objects</a></b>(1)</p>
<p>Count unpacked number of objects and their disk consumption.</p>
<p><b>git-diagnose</b>(1)</p>
<p>Generate a zip archive of diagnostic information.</p>
<p><b><a href="/docs/linux/man/1-git-difftool/">git-difftool</a></b>(1)</p>
<p>Show changes using common diff tools.</p>
<p><b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1)</p>
<p>Verifies the connectivity and validity of the objects in the database.</p>
<p><b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1)</p>
<p>Display help information about Git.</p>
<p><b><a href="/docs/linux/man/1-git-instaweb/">git-instaweb</a></b>(1)</p>
<p>Instantly browse your working repository in gitweb.</p>
<p><b><a href="/docs/linux/man/1-git-merge-tree/">git-merge-tree</a></b>(1)</p>
<p>Perform merge without touching index or working tree.</p>
<p><b><a href="/docs/linux/man/1-git-rerere/">git-rerere</a></b>(1)</p>
<p>Reuse recorded resolution of conflicted merges.</p>
<p><b><a href="/docs/linux/man/1-git-show-branch/">git-show-branch</a></b>(1)</p>
<p>Show branches and their commits.</p>
<p><b><a href="/docs/linux/man/1-git-verify-commit/">git-verify-commit</a></b>(1)</p>
<p>Check the GPG signature of commits.</p>
<p><b><a href="/docs/linux/man/1-git-verify-tag/">git-verify-tag</a></b>(1)</p>
<p>Check the GPG signature of tags.</p>
<p><b><a href="/docs/linux/man/1-git-version/">git-version</a></b>(1)</p>
<p>Display version information about Git.</p>
<p><b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1)</p>
<p>Show logs with differences each commit introduces.</p>
<p><b><a href="/docs/linux/man/1-gitweb/">gitweb</a></b>(1)</p>
<p>Git web interface (web frontend to Git repositories).</p> <h3>Interacting with Others</h3>
<p>These commands are to interact with foreign SCM and with other people via patch over e-mail.</p>
<p><b><a href="/docs/linux/man/1-git-archimport/">git-archimport</a></b>(1)</p>
<p>Import a GNU Arch repository into Git.</p>
<p><b><a href="/docs/linux/man/1-git-cvsexportcommit/">git-cvsexportcommit</a></b>(1)</p>
<p>Export a single commit to a CVS checkout.</p>
<p><b><a href="/docs/linux/man/1-git-cvsimport/">git-cvsimport</a></b>(1)</p>
<p>Salvage your data out of another SCM people love to hate.</p>
<p><b><a href="/docs/linux/man/1-git-cvsserver/">git-cvsserver</a></b>(1)</p>
<p>A CVS server emulator for Git.</p>
<p><b><a href="/docs/linux/man/1-git-imap-send/">git-imap-send</a></b>(1)</p>
<p>Send a collection of patches from stdin to an IMAP folder.</p>
<p><b><a href="/docs/linux/man/1-git-p4/">git-p4</a></b>(1)</p>
<p>Import from and submit to Perforce repositories.</p>
<p><b><a href="/docs/linux/man/1-git-quiltimport/">git-quiltimport</a></b>(1)</p>
<p>Applies a quilt patchset onto the current branch.</p>
<p><b><a href="/docs/linux/man/1-git-request-pull/">git-request-pull</a></b>(1)</p>
<p>Generates a summary of pending changes.</p>
<p><b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1)</p>
<p>Send a collection of patches as emails.</p>
<p><b><a href="/docs/linux/man/1-git-svn/">git-svn</a></b>(1)</p>
<p>Bidirectional operation between a Subversion repository and Git.</p> <h3>Reset, restore and revert</h3>
<p>There are three commands with similar names: <b>git</b> <b>reset</b>, <b>git</b> <b>restore</b> and <b>git</b> <b>revert</b>.</p>

<p>•<b><a href="/docs/linux/man/1-git-revert/">git-revert</a></b>(1) is about making a new commit that reverts the changes made by other commits.</p>

<p>•<b><a href="/docs/linux/man/1-git-restore/">git-restore</a></b>(1) is about restoring files in the working tree from either the index or another commit. This command does not update your branch. The command can also be used to restore files in the index from another commit.</p>

<p>•<b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1) is about updating your branch, moving the tip in order to add or remove commits from the branch. This operation changes the commit history.</p><p><b>git</b> <b>reset</b> can also be used to restore the index, overlapping with <b>git</b> <b>restore</b>.</p> <h2>LOW-LEVEL COMMANDS (PLUMBING)</h2>
<p>Although Git includes its own porcelain layer, its low-level commands are sufficient to support development of alternative porcelains. Developers of such porcelains might start by reading about <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1) and <b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1).</p>
<p>The interface (input, output, set of options and the semantics) to these low-level commands are meant to be a lot more stable than Porcelain level commands, because these commands are primarily for scripted use. The interface to Porcelain commands on the other hand are subject to change in order to improve the end user experience.</p>
<p>The following description divides the low-level commands into commands that manipulate objects (in the repository, index, and working tree), commands that interrogate and compare objects, and commands that move objects and references between repositories.</p> <h3>Manipulation commands</h3>
<p><b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1)</p>
<p>Apply a patch to files and/or to the index.</p>
<p><b><a href="/docs/linux/man/1-git-checkout-index/">git-checkout-index</a></b>(1)</p>
<p>Copy files from the index to the working tree.</p>
<p><b><a href="/docs/linux/man/1-git-commit-graph/">git-commit-graph</a></b>(1)</p>
<p>Write and verify Git commit-graph files.</p>
<p><b><a href="/docs/linux/man/1-git-commit-tree/">git-commit-tree</a></b>(1)</p>
<p>Create a new commit object.</p>
<p><b><a href="/docs/linux/man/1-git-hash-object/">git-hash-object</a></b>(1)</p>
<p>Compute object ID and optionally create an object from a file.</p>
<p><b><a href="/docs/linux/man/1-git-index-pack/">git-index-pack</a></b>(1)</p>
<p>Build pack index file for an existing packed archive.</p>
<p><b><a href="/docs/linux/man/1-git-merge-file/">git-merge-file</a></b>(1)</p>
<p>Run a three-way file merge.</p>
<p><b><a href="/docs/linux/man/1-git-merge-index/">git-merge-index</a></b>(1)</p>
<p>Run a merge for files needing merging.</p>
<p><b><a href="/docs/linux/man/1-git-mktag/">git-mktag</a></b>(1)</p>
<p>Creates a tag object with extra validation.</p>
<p><b><a href="/docs/linux/man/1-git-mktree/">git-mktree</a></b>(1)</p>
<p>Build a tree-object from ls-tree formatted text.</p>
<p><b><a href="/docs/linux/man/1-git-multi-pack-index/">git-multi-pack-index</a></b>(1)</p>
<p>Write and verify multi-pack-indexes.</p>
<p><b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1)</p>
<p>Create a packed archive of objects.</p>
<p><b><a href="/docs/linux/man/1-git-prune-packed/">git-prune-packed</a></b>(1)</p>
<p>Remove extra objects that are already in pack files.</p>
<p><b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1)</p>
<p>Reads tree information into the index.</p>
<p><b>git-replay</b>(1)</p>
<p>EXPERIMENTAL: Replay commits on a new base, works with bare repos too.</p>
<p><b><a href="/docs/linux/man/1-git-symbolic-ref/">git-symbolic-ref</a></b>(1)</p>
<p>Read, modify and delete symbolic refs.</p>
<p><b><a href="/docs/linux/man/1-git-unpack-objects/">git-unpack-objects</a></b>(1)</p>
<p>Unpack objects from a packed archive.</p>
<p><b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)</p>
<p>Register file contents in the working tree to the index.</p>
<p><b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1)</p>
<p>Update the object name stored in a ref safely.</p>
<p><b><a href="/docs/linux/man/1-git-write-tree/">git-write-tree</a></b>(1)</p>
<p>Create a tree object from the current index.</p> <h3>Interrogation commands</h3>
<p><b><a href="/docs/linux/man/1-git-cat-file/">git-cat-file</a></b>(1)</p>
<p>Provide contents or details of repository objects.</p>
<p><b><a href="/docs/linux/man/1-git-cherry/">git-cherry</a></b>(1)</p>
<p>Find commits yet to be applied to upstream.</p>
<p><b><a href="/docs/linux/man/1-git-diff-files/">git-diff-files</a></b>(1)</p>
<p>Compares files in the working tree and the index.</p>
<p><b><a href="/docs/linux/man/1-git-diff-index/">git-diff-index</a></b>(1)</p>
<p>Compare a tree to the working tree or index.</p>
<p><b>git-diff-pairs</b>(1)</p>
<p>Compare the content and mode of provided blob pairs.</p>
<p><b><a href="/docs/linux/man/1-git-diff-tree/">git-diff-tree</a></b>(1)</p>
<p>Compares the content and mode of blobs found via two tree objects.</p>
<p><b><a href="/docs/linux/man/1-git-for-each-ref/">git-for-each-ref</a></b>(1)</p>
<p>Output information on each ref.</p>
<p><b><a href="/docs/linux/man/1-git-for-each-repo/">git-for-each-repo</a></b>(1)</p>
<p>Run a Git command on a list of repositories.</p>
<p><b>git-format-rev</b>(1)</p>
<p>EXPERIMENTAL: Pretty format revisions on demand.</p>
<p><b><a href="/docs/linux/man/1-git-get-tar-commit-id/">git-get-tar-commit-id</a></b>(1)</p>
<p>Extract commit ID from an archive created using git-archive.</p>
<p><b>git-last-modified</b>(1)</p>
<p>EXPERIMENTAL: Show when files were last modified.</p>
<p><b><a href="/docs/linux/man/1-git-ls-files/">git-ls-files</a></b>(1)</p>
<p>Show information about files in the index and the working tree.</p>
<p><b><a href="/docs/linux/man/1-git-ls-remote/">git-ls-remote</a></b>(1)</p>
<p>List references in a remote repository.</p>
<p><b><a href="/docs/linux/man/1-git-ls-tree/">git-ls-tree</a></b>(1)</p>
<p>List the contents of a tree object.</p>
<p><b><a href="/docs/linux/man/1-git-merge-base/">git-merge-base</a></b>(1)</p>
<p>Find as good common ancestors as possible for a merge.</p>
<p><b><a href="/docs/linux/man/1-git-name-rev/">git-name-rev</a></b>(1)</p>
<p>Find symbolic names for given revs.</p>
<p><b><a href="/docs/linux/man/1-git-pack-redundant/">git-pack-redundant</a></b>(1)</p>
<p>Find redundant pack files.</p>
<p><b>git-repo</b>(1)</p>
<p>Retrieve information about the repository.</p>
<p><b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1)</p>
<p>Lists commit objects in reverse chronological order.</p>
<p><b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1)</p>
<p>Pick out and massage parameters.</p>
<p><b><a href="/docs/linux/man/1-git-show-index/">git-show-index</a></b>(1)</p>
<p>Show packed archive index.</p>
<p><b><a href="/docs/linux/man/1-git-show-ref/">git-show-ref</a></b>(1)</p>
<p>List references in a local repository.</p>
<p><b><a href="/docs/linux/man/1-git-unpack-file/">git-unpack-file</a></b>(1)</p>
<p>Creates a temporary file with a blob’s contents.</p>
<p><b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1)</p>
<p>Show a Git logical variable.</p>
<p><b><a href="/docs/linux/man/1-git-verify-pack/">git-verify-pack</a></b>(1)</p>
<p>Validate packed Git archive files.</p>
<p>In general, the interrogate commands do not touch the files in the working tree.</p> <h3>Syncing repositories</h3>
<p><b><a href="/docs/linux/man/1-git-daemon/">git-daemon</a></b>(1)</p>
<p>A really simple server for Git repositories.</p>
<p><b><a href="/docs/linux/man/1-git-fetch-pack/">git-fetch-pack</a></b>(1)</p>
<p>Receive missing objects from another repository.</p>
<p><b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1)</p>
<p>Server side implementation of Git over HTTP.</p>
<p><b><a href="/docs/linux/man/1-git-send-pack/">git-send-pack</a></b>(1)</p>
<p>Push objects over Git protocol to another repository.</p>
<p><b>git-update-server-info</b>(1)</p>
<p>Update auxiliary info file to help dumb servers.</p>
<p>The following are helper commands used by the above; end users typically do not use them directly.</p>
<p><b><a href="/docs/linux/man/1-git-http-fetch/">git-http-fetch</a></b>(1)</p>
<p>Download from a remote Git repository via HTTP.</p>
<p><b><a href="/docs/linux/man/1-git-http-push/">git-http-push</a></b>(1)</p>
<p>Push objects over HTTP/DAV to another repository.</p>
<p><b><a href="/docs/linux/man/1-git-receive-pack/">git-receive-pack</a></b>(1)</p>
<p>Receive what is pushed into the repository.</p>
<p><b><a href="/docs/linux/man/1-git-shell/">git-shell</a></b>(1)</p>
<p>Restricted login shell for Git-only SSH access.</p>
<p><b><a href="/docs/linux/man/1-git-upload-archive/">git-upload-archive</a></b>(1)</p>
<p>Send archive back to git-archive.</p>
<p><b><a href="/docs/linux/man/1-git-upload-pack/">git-upload-pack</a></b>(1)</p>
<p>Send objects packed back to git-fetch-pack.</p> <h3>Internal helper commands</h3>
<p>These are internal helper commands used by other commands; end users typically do not use them directly.</p>
<p><b><a href="/docs/linux/man/1-git-check-attr/">git-check-attr</a></b>(1)</p>
<p>Display gitattributes information.</p>
<p><b><a href="/docs/linux/man/1-git-check-ignore/">git-check-ignore</a></b>(1)</p>
<p>Debug gitignore / exclude files.</p>
<p><b><a href="/docs/linux/man/1-git-check-mailmap/">git-check-mailmap</a></b>(1)</p>
<p>Show canonical names and email addresses of contacts.</p>
<p><b><a href="/docs/linux/man/1-git-check-ref-format/">git-check-ref-format</a></b>(1)</p>
<p>Ensures that a reference name is well formed.</p>
<p><b><a href="/docs/linux/man/1-git-column/">git-column</a></b>(1)</p>
<p>Display data in columns.</p>
<p><b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1)</p>
<p>Retrieve and store user credentials.</p>
<p><b><a href="/docs/linux/man/1-git-credential-cache/">git-credential-cache</a></b>(1)</p>
<p>Helper to temporarily store passwords in memory.</p>
<p><b><a href="/docs/linux/man/1-git-credential-store/">git-credential-store</a></b>(1)</p>
<p>Helper to store credentials on disk.</p>
<p><b><a href="/docs/linux/man/1-git-fmt-merge-msg/">git-fmt-merge-msg</a></b>(1)</p>
<p>Produce a merge commit message.</p>
<p><b>git-hook</b>(1)</p>
<p>Run Git hooks.</p>
<p><b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)</p>
<p>Add or parse structured information in commit messages.</p>
<p><b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1)</p>
<p>Extracts patch and authorship from a single e-mail message.</p>
<p><b><a href="/docs/linux/man/1-git-mailsplit/">git-mailsplit</a></b>(1)</p>
<p>Simple UNIX mbox splitter program.</p>
<p><b><a href="/docs/linux/man/1-git-merge-one-file/">git-merge-one-file</a></b>(1)</p>
<p>The standard helper program to use with git-merge-index.</p>
<p><b><a href="/docs/linux/man/1-git-patch-id/">git-patch-id</a></b>(1)</p>
<p>Compute unique IDs for patches.</p>
<p><b><a href="/docs/linux/man/1-git-sh-i18n/">git-sh-i18n</a></b>(1)</p>
<p>Git’s i18n setup code for shell scripts.</p>
<p><b><a href="/docs/linux/man/1-git-sh-setup/">git-sh-setup</a></b>(1)</p>
<p>Common Git shell script setup code.</p>
<p><b><a href="/docs/linux/man/1-git-stripspace/">git-stripspace</a></b>(1)</p>
<p>Remove unnecessary whitespace.</p>
<p><b>git-url-parse</b>(1)</p>
<p>Parse and extract git URL components.</p> <h2>GUIDES</h2>
<p>The following documentation pages are guides about Git concepts.</p>
<p><b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7)</p>
<p>A Git core tutorial for developers.</p>
<p><b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7)</p>
<p>Providing usernames and passwords to Git.</p>
<p><b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7)</p>
<p>Git for CVS users.</p>
<p><b><a href="/docs/linux/man/7-gitdiffcore/">gitdiffcore</a></b>(7)</p>
<p>Tweaking diff output.</p>
<p><b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7)</p>
<p>A useful minimum set of commands for Everyday Git.</p>
<p><b><a href="/docs/linux/man/7-gitfaq/">gitfaq</a></b>(7)</p>
<p>Frequently asked questions about using Git.</p>
<p><b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7)</p>
<p>A Git Glossary.</p>
<p><b><a href="/docs/linux/man/7-gitnamespaces/">gitnamespaces</a></b>(7)</p>
<p>Git namespaces.</p>
<p><b><a href="/docs/linux/man/7-gitremote-helpers/">gitremote-helpers</a></b>(7)</p>
<p>Helper programs to interact with remote repositories.</p>
<p><b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7)</p>
<p>Mounting one repository inside another.</p>
<p><b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7)</p>
<p>A tutorial introduction to Git.</p>
<p><b><a href="/docs/linux/man/7-gittutorial-2/">gittutorial-2</a></b>(7)</p>
<p>A tutorial introduction to Git: part two.</p>
<p><b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7)</p>
<p>An overview of recommended workflows with Git.</p> <h2>REPOSITORY, COMMAND AND FILE INTERFACES</h2>
<p>This documentation discusses repository and command interfaces which users are expected to interact with directly. See <b>--user-formats</b> in <b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1) for more details on the criteria.</p>
<p><b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)</p>
<p>Defining attributes per path.</p>
<p><b><a href="/docs/linux/man/7-gitcli/">gitcli</a></b>(7)</p>
<p>Git command-line interface and conventions.</p>
<p><b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)</p>
<p>Hooks used by Git.</p>
<p><b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)</p>
<p>Specifies intentionally untracked files to ignore.</p>
<p><b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5)</p>
<p>Map author/committer names and/or E-Mail addresses.</p>
<p><b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5)</p>
<p>Defining submodule properties.</p>
<p><b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5)</p>
<p>Git Repository Layout.</p>
<p><b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)</p>
<p>Specifying revisions and ranges for Git.</p> <h2>FILE FORMATS, PROTOCOLS AND OTHER DEVELOPER INTERFACES</h2>
<p>This documentation discusses file formats, over-the-wire protocols and other git developer interfaces. See <b>--developer-interfaces</b> in <b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1).</p>
<p><b>gitformat-bundle</b>(5)</p>
<p>The bundle file format.</p>
<p><b>gitformat-chunk</b>(5)</p>
<p>Chunk-based file formats.</p>
<p><b>gitformat-commit-graph</b>(5)</p>
<p>Git commit-graph format.</p>
<p><b>gitformat-index</b>(5)</p>
<p>Git index format.</p>
<p><b>gitformat-pack</b>(5)</p>
<p>Git pack format.</p>
<p><b>gitformat-signature</b>(5)</p>
<p>Git cryptographic signature formats.</p>
<p><b>gitprotocol-capabilities</b>(5)</p>
<p>Protocol v0 and v1 capabilities.</p>
<p><b>gitprotocol-common</b>(5)</p>
<p>Things common to various protocols.</p>
<p><b>gitprotocol-http</b>(5)</p>
<p>Git HTTP-based protocols.</p>
<p><b>gitprotocol-pack</b>(5)</p>
<p>How packs are transferred over-the-wire.</p>
<p><b>gitprotocol-v2</b>(5)</p>
<p>Git Wire Protocol, Version 2.</p> <h2>CONFIGURATION MECHANISM</h2>
<p>Git uses a simple text format to store customizations that are per repository and are per user. Such a configuration file may look like this:</p>
 <pre>#
# A '#' or ';' character indicates a comment.
#
; core variables
[core]
        ; Don't trust file modes
        filemode = false
; user identity
[user]
        name = &quot;Junio C Hamano&quot;
        email = &quot;gitster@pobox.com&quot;</pre> 
<p>Various commands read from the configuration file and adjust their operation accordingly. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for a list and more details about the configuration mechanism.</p> <h2>IDENTIFIER TERMINOLOGY</h2>
<p>&lt;object&gt;</p>
<p>Indicates the object name for any type of object.</p>
<p>&lt;blob&gt;</p>
<p>Indicates a blob object name.</p>
<p>&lt;tree&gt;</p>
<p>Indicates a tree object name.</p>
<p>&lt;commit&gt;</p>
<p>Indicates a commit object name.</p>
<p>&lt;tree-ish&gt;</p>
<p>Indicates a tree, commit or tag object name. A command that takes a &lt;tree-ish&gt; argument ultimately wants to operate on a &lt;tree&gt; object but automatically dereferences &lt;commit&gt; and &lt;tag&gt; objects that point at a &lt;tree&gt;.</p>
<p>&lt;commit-ish&gt;</p>
<p>Indicates a commit or tag object name. A command that takes a &lt;commit-ish&gt; argument ultimately wants to operate on a &lt;commit&gt; object but automatically dereferences &lt;tag&gt; objects that point at a &lt;commit&gt;.</p>
<p>&lt;type&gt;</p>
<p>Indicates that an object type is required. Currently one of: <b>blob</b>, <b>tree</b>, <b>commit</b>, or <b>tag</b>.</p>
<p>&lt;file&gt;</p>
<p>Indicates a filename - almost always relative to the root of the tree structure <b>GIT_INDEX_FILE</b> describes.</p> <h2>SYMBOLIC IDENTIFIERS</h2>
<p>Any Git command accepting any &lt;object&gt; can also use the following symbolic notation:</p>
<p>HEAD</p>
<p>indicates the head of the current branch.</p>
<p>&lt;tag&gt;</p>
<p>a valid tag <i>name</i> (i.e. a <b>refs/tags/</b><i>&lt;tag&gt;</i> reference).</p>
<p>&lt;head&gt;</p>
<p>a valid head <i>name</i> (i.e. a <b>refs/heads/</b><i>&lt;head&gt;</i> reference).</p>
<p>For a more complete list of ways to spell object names, see &quot;SPECIFYING REVISIONS&quot; section in <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p> <h2>FILE/DIRECTORY STRUCTURE</h2>
<p>Please see the <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) document.</p>
<p>Read <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for more details about each hook.</p>
<p>Higher level SCMs may provide and manage additional information in the <b>$GIT_DIR</b>.</p> <h2>TERMINOLOGY</h2>
<p>Please see <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Various Git commands pay attention to environment variables and change their behavior. The environment variables marked as &quot;Boolean&quot; take their values the same way as Boolean valued configuration variables, i.e., &quot;true&quot;, &quot;yes&quot;, &quot;on&quot; and positive numbers are taken as &quot;yes&quot;, while &quot;false&quot;, &quot;no&quot;, &quot;off&quot;, and &quot;0&quot; are taken as &quot;no&quot;.</p>
<p>Here are the variables:</p> <h3>System</h3>
<p><b>HOME</b></p>
<p>Specifies the path to the user’s home directory. On Windows, if unset, Git will set a process environment variable equal to: <b>$HOMEDRIVE$HOMEPATH</b> if both <b>$HOMEDRIVE</b> and <b>$HOMEPATH</b> exist; otherwise <b>$USERPROFILE</b> if <b>$USERPROFILE</b> exists.</p>
<p><b>PATH</b></p>
<p>When a user runs <i>git &lt;command&gt;</i> that is not part of the core Git programs (installed in GIT_EXEC_PATH), <i>git-&lt;command&gt;</i> that is runnable by the user in a directory on <b>$PATH</b> is invoked. Argument passed after the command name are passed as-is to the program. To execute <b>git</b> <i>&lt;foo&gt;</i>, <b>git</b> finds command <i>&lt;foo&gt;</i> (either a core Git program found in <i>GIT_EXEC_PATH</i>, or a custom one in a directory on <i>PATH</i>), before trying <b>foo</b> as an alias.</p> <h3>The Git Repository</h3>
<p>These environment variables apply to <i>all</i> core Git commands. Nb: it is worth noting that they may be used/overridden by SCMS sitting above Git so take care if using a foreign front-end.</p>
<p><b>GIT_INDEX_FILE</b></p>
<p>This environment variable specifies an alternate index file. If not specified, the default of <b>$GIT_DIR/index</b> is used.</p>
<p><b>GIT_INDEX_VERSION</b></p>
<p>This environment variable specifies what index version is used when writing the index file out. It won’t affect existing index files. By default index file version 2 or 3 is used. See <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1) for more information.</p>
<p><b>GIT_OBJECT_DIRECTORY</b></p>
<p>If the object storage directory is specified via this environment variable then the sha1 directories are created underneath - otherwise the default <b>$GIT_DIR/objects</b> directory is used.</p>
<p><b>GIT_ALTERNATE_OBJECT_DIRECTORIES</b></p>
<p>Due to the immutable nature of Git objects, old objects can be archived into shared, read-only directories. This variable specifies a &quot;:&quot; separated (on Windows &quot;;&quot; separated) list of Git object directories which can be used to search for Git objects. New objects will not be written to these directories.</p><p>Entries that begin with &quot; (double-quote) will be interpreted as C-style quoted paths, removing leading and trailing double-quotes and respecting backslash escapes. E.g., the value &quot;path-with-\&quot;-and-:-in-it&quot;:vanilla-path has two paths: <b>path-with-</b>&quot;-and-:-in-it and <b>vanilla-path</b>.</p> <p><b>GIT_DIR</b></p>
<p>If the <b>GIT_DIR</b> environment variable is set then it specifies a path to use instead of the default <b>.git</b> for the base of the repository. The <b>--git-dir</b> command-line option also sets this value.</p>
<p><b>GIT_WORK_TREE</b></p>
<p>Set the path to the root of the working tree. This can also be controlled by the <b>--work-tree</b> command-line option and the core.worktree configuration variable.</p>
<p><b>GIT_NAMESPACE</b></p>
<p>Set the Git namespace; see <b><a href="/docs/linux/man/7-gitnamespaces/">gitnamespaces</a></b>(7) for details. The <b>--namespace</b> command-line option also sets this value.</p>
<p><b>GIT_CEILING_DIRECTORIES</b></p>
<p>This should be a colon-separated list of absolute paths. If set, it is a list of directories that Git should not chdir up into while looking for a repository directory (useful for excluding slow-loading network directories). It will not exclude the current working directory or a GIT_DIR set on the command line or in the environment. Normally, Git has to read the entries in this list and resolve any symlink that might be present in order to compare them with the current directory. However, if even this access is slow, you can add an empty entry to the list to tell Git that the subsequent entries are not symlinks and needn’t be resolved; e.g., <b>GIT_CEILING_DIRECTORIES=/maybe/symlink::/very/slow/non/symlink</b>.</p>
<p><b>GIT_DISCOVERY_ACROSS_FILESYSTEM</b></p>
<p>When run in a directory that does not have &quot;.git&quot; repository directory, Git tries to find such a directory in the parent directories to find the top of the working tree, but by default it does not cross filesystem boundaries. This Boolean environment variable can be set to true to tell Git not to stop at filesystem boundaries. Like <b>GIT_CEILING_DIRECTORIES</b>, this will not affect an explicit repository directory set via <b>GIT_DIR</b> or on the command line.</p>
<p><b>GIT_COMMON_DIR</b></p>
<p>If this variable is set to a path, non-worktree files that are normally in $GIT_DIR will be taken from this path instead. Worktree-specific files such as HEAD or index are taken from $GIT_DIR. See <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) and <b><a href="/docs/linux/man/1-git-worktree/">git-worktree</a></b>(1) for details. This variable has lower precedence than other path variables such as GIT_INDEX_FILE, GIT_OBJECT_DIRECTORY...</p>
<p><b>GIT_DEFAULT_HASH</b></p>
<p>If this variable is set, the default hash algorithm for new repositories will be set to this value. This value is ignored when cloning and the setting of the remote repository is always used. The default is &quot;sha1&quot;. See <b>--object-format</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1).</p>
<p><b>GIT_DEFAULT_REF_FORMAT</b></p>
<p>If this variable is set, the default reference backend format for new repositories will be set to this value. The default is &quot;files&quot;. See <b>--ref-format</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1).</p>
<p><b>GIT_REFERENCE_BACKEND</b></p>
<p>Specify which reference backend to be used along with its URI. See <b>extensions.refStorage</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details. Overrides the config variable when used.</p> <h3>Git Commits</h3>
<p><b>GIT_AUTHOR_NAME</b></p>
<p>The human-readable name used in the author identity when creating commit or tag objects, or when writing reflogs. Overrides the <b>user.name</b> and <b>author.name</b> configuration settings.</p>
<p><b>GIT_AUTHOR_EMAIL</b></p>
<p>The email address used in the author identity when creating commit or tag objects, or when writing reflogs. Overrides the <b>user.email</b> and <b>author.email</b> configuration settings.</p>
<p><b>GIT_AUTHOR_DATE</b></p>
<p>The date used for the author identity when creating commit or tag objects, or when writing reflogs. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for valid formats.</p>
<p><b>GIT_COMMITTER_NAME</b></p>
<p>The human-readable name used in the committer identity when creating commit or tag objects, or when writing reflogs. Overrides the <b>user.name</b> and <b>committer.name</b> configuration settings.</p>
<p><b>GIT_COMMITTER_EMAIL</b></p>
<p>The email address used in the author identity when creating commit or tag objects, or when writing reflogs. Overrides the <b>user.email</b> and <b>committer.email</b> configuration settings.</p>
<p><b>GIT_COMMITTER_DATE</b></p>
<p>The date used for the committer identity when creating commit or tag objects, or when writing reflogs. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for valid formats.</p>
<p><b>EMAIL</b></p>
<p>The email address used in the author and committer identities if no other relevant environment variable or configuration setting has been set.</p> <h3>Git Diffs</h3>
<p><b>GIT_DIFF_OPTS</b></p>
<p>Only valid setting is &quot;--unified=??&quot; or &quot;-u??&quot; to set the number of context lines shown when a unified diff is created. This takes precedence over any &quot;-U&quot; or &quot;--unified&quot; option value passed on the Git diff command line.</p>
<p><b>GIT_EXTERNAL_DIFF</b></p>
<p>When the environment variable <b>GIT_EXTERNAL_DIFF</b> is set, the program named by it is called to generate diffs, and Git does not use its builtin diff machinery. For a path that is added, removed, or modified, <b>GIT_EXTERNAL_DIFF</b> is called with 7 parameters:</p> <pre>path old-file old-hex old-mode new-file new-hex new-mode</pre> <p>where:</p> <p>&lt;old|new&gt;-file</p>
<p>are files GIT_EXTERNAL_DIFF can use to read the contents of &lt;old|new&gt;,</p>
<p>&lt;old|new&gt;-hex</p>
<p>are the 40-hexdigit SHA-1 hashes,</p>
<p>&lt;old|new&gt;-mode</p>
<p>are the octal representation of the file modes.</p><p>The file parameters can point at the user’s working file (e.g. <b>new-file</b> in &quot;git-diff-files&quot;), <b>/dev/null</b> (e.g. <b>old-file</b> when a new file is added), or a temporary file (e.g. <b>old-file</b> in the index). <b>GIT_EXTERNAL_DIFF</b> should not worry about unlinking the temporary file — it is removed when <b>GIT_EXTERNAL_DIFF</b> exits.</p>
<p>For a path that is unmerged, <b>GIT_EXTERNAL_DIFF</b> is called with 1 parameter, &lt;path&gt;.</p>
<p>For each path <b>GIT_EXTERNAL_DIFF</b> is called, two environment variables, <b>GIT_DIFF_PATH_COUNTER</b> and <b>GIT_DIFF_PATH_TOTAL</b> are set.</p> <p><b>GIT_EXTERNAL_DIFF_TRUST_EXIT_CODE</b></p>
<p>If this Boolean environment variable is set to true then the <b>GIT_EXTERNAL_DIFF</b> command is expected to return exit code 0 if it considers the input files to be equal or 1 if it considers them to be different, like <b>diff</b>(<b>1</b>). If it is set to false, which is the default, then the command is expected to return exit code 0 regardless of equality. Any other exit code causes Git to report a fatal error.</p>
<p><b>GIT_DIFF_PATH_COUNTER</b></p>
<p>A 1-based counter incremented by one for every path.</p>
<p><b>GIT_DIFF_PATH_TOTAL</b></p>
<p>The total number of paths.</p> <h3>other</h3>
<p><b>GIT_MERGE_VERBOSITY</b></p>
<p>A number controlling the amount of output shown by the recursive merge strategy. Overrides merge.verbosity. See <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1)</p>
<p><b>GIT_PAGER</b></p>
<p>This environment variable overrides <b>$PAGER</b>. If it is set to an empty string or to the value &quot;cat&quot;, Git will not launch a pager. See also the <b>core.pager</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>GIT_PROGRESS_DELAY</b></p>
<p>A number controlling how many seconds to delay before showing optional progress indicators. Defaults to 1.</p>
<p><b>GIT_EDITOR</b></p>
<p>This environment variable overrides <b>$EDITOR</b> and <b>$VISUAL</b>. It is used by several Git commands when, on interactive mode, an editor is to be launched. See also <b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1) and the <b>core.editor</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>GIT_SEQUENCE_EDITOR</b></p>
<p>This environment variable overrides the configured Git editor when editing the todo list of an interactive rebase. See also <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) and the <b>sequence.editor</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>GIT_SSH</b>, <b>GIT_SSH_COMMAND</b></p>
<p>If either of these environment variables is set then <i>git fetch</i> and <i>git push</i> will use the specified command instead of <i>ssh</i> when they need to connect to a remote system. The command-line parameters passed to the configured command are determined by the ssh variant. See <b>ssh.variant</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for details.</p><p><b>$GIT_SSH_COMMAND</b> takes precedence over <b>$GIT_SSH</b>, and is interpreted by the shell, which allows additional arguments to be included. <b>$GIT_SSH</b> on the other hand must be just the path to a program (which can be a wrapper shell script, if additional arguments are needed).</p>
<p>Usually it is easier to configure any desired options through your personal <b>.ssh/config</b> file. Please consult your ssh documentation for further details.</p> <p><b>GIT_SSH_VARIANT</b></p>
<p>If this environment variable is set, it overrides Git’s autodetection whether <b>GIT_SSH</b>/<b>GIT_SSH_COMMAND</b>/<b>core.sshCommand</b> refer to OpenSSH, plink or tortoiseplink. This variable overrides the config setting <b>ssh.variant</b> that serves the same purpose.</p>
<p><b>GIT_SSL_NO_VERIFY</b></p>
<p>Setting and exporting this environment variable to any value tells Git not to verify the SSL certificate when fetching or pushing over HTTPS.</p>
<p><b>GIT_ATTR_SOURCE</b></p>
<p>Sets the treeish that gitattributes will be read from.</p>
<p><b>GIT_ASKPASS</b></p>
<p>If this environment variable is set, then Git commands which need to acquire passwords or passphrases (e.g. for HTTP or IMAP authentication) will call this program with a suitable prompt as command-line argument and read the password from its STDOUT. See also the <b>core.askPass</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>GIT_TERMINAL_PROMPT</b></p>
<p>If this Boolean environment variable is set to false, git will not prompt on the terminal (e.g., when asking for HTTP authentication).</p>
<p><b>GIT_CONFIG_GLOBAL</b>, <b>GIT_CONFIG_SYSTEM</b></p>
<p>Take the configuration from the given files instead from global or system-level configuration files. If <b>GIT_CONFIG_SYSTEM</b> is set, the system config file defined at build time (usually <b>/etc/gitconfig</b>) will not be read. Likewise, if <b>GIT_CONFIG_GLOBAL</b> is set, neither <b>$HOME/.gitconfig</b> nor <b>$XDG_CONFIG_HOME/git/config</b> will be read. Can be set to <b>/dev/null</b> to skip reading configuration files of the respective level.</p>
<p><b>GIT_CONFIG_NOSYSTEM</b></p>
<p>Whether to skip reading settings from the system-wide <b>$</b>(<b>prefix</b>)<b>/etc/gitconfig</b> file. This Boolean environment variable can be used along with <b>$HOME</b> and <b>$XDG_CONFIG_HOME</b> to create a predictable environment for a picky script, or you can set it to true to temporarily avoid using a buggy <b>/etc/gitconfig</b> file while waiting for someone with sufficient permissions to fix it.</p>
<p><b>GIT_FLUSH</b></p>
<p>If this Boolean environment variable is set to true, then commands such as <i>git blame</i> (in incremental mode), <i>git rev-list</i>, <i>git log</i>, <i>git check-attr</i> and <i>git check-ignore</i> will force a flush of the output stream after each record have been flushed. If this variable is set to false, the output of these commands will be done using completely buffered I/O. If this environment variable is not set, Git will choose buffered or record-oriented flushing based on whether stdout appears to be redirected to a file or not.</p>
<p><b>GIT_TRACE</b></p>
<p>Enables general trace messages, e.g. alias expansion, built-in command execution and external command execution.</p><p>If this variable is set to &quot;1&quot;, &quot;2&quot; or &quot;true&quot; (comparison is case insensitive), trace messages will be printed to stderr.</p>
<p>If the variable is set to an integer value greater than 2 and lower than 10 (strictly) then Git will interpret this value as an open file descriptor and will try to write the trace messages into this file descriptor.</p>
<p>Alternatively, if the variable is set to an absolute path (starting with a <i>/</i> character), Git will interpret this as a file path and will try to append the trace messages to it.</p>
<p>Unsetting the variable, or setting it to empty, &quot;0&quot; or &quot;false&quot; (case insensitive) disables trace messages.</p> <p><b>GIT_TRACE_FSMONITOR</b></p>
<p>Enables trace messages for the filesystem monitor extension. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_PACK_ACCESS</b></p>
<p>Enables trace messages for all accesses to any packs. For each access, the pack file name and an offset in the pack is recorded. This may be helpful for troubleshooting some pack-related performance problems. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_PACKET</b></p>
<p>Enables trace messages for all packets coming in or out of a given program. This can help with debugging object negotiation or other protocol issues. Tracing is turned off at a packet starting with &quot;PACK&quot; (but see <b>GIT_TRACE_PACKFILE</b> below). See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_PACKFILE</b></p>
<p>Enables tracing of packfiles sent or received by a given program. Unlike other trace output, this trace is verbatim: no headers, and no quoting of binary data. You almost certainly want to direct into a file (e.g., <b>GIT_TRACE_PACKFILE=/tmp/my.pack</b>) rather than displaying it on the terminal or mixing it with other trace output.</p><p>Note that this is currently only implemented for the client side of clones and fetches.</p> <p><b>GIT_TRACE_PERFORMANCE</b></p>
<p>Enables performance related trace messages, e.g. total execution time of each Git command. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_REFS</b></p>
<p>Enables trace messages for operations on the ref database. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_SETUP</b></p>
<p>Enables trace messages printing the .git, working tree and current working directory after Git has completed its setup phase. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_SHALLOW</b></p>
<p>Enables trace messages that can help debugging fetching / cloning of shallow repositories. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_CURL</b></p>
<p>Enables a curl full trace dump of all incoming and outgoing data, including descriptive information, of the git transport protocol. This is similar to doing curl <b>--trace-ascii</b> on the command line. See <b>GIT_TRACE</b> for available trace output options.</p>
<p><b>GIT_TRACE_CURL_NO_DATA</b></p>
<p>When a curl trace is enabled (see <b>GIT_TRACE_CURL</b> above), do not dump data (that is, only dump info lines and headers).</p>
<p><b>GIT_TRACE2</b></p>
<p>Enables more detailed trace messages from the &quot;trace2&quot; library. Output from <b>GIT_TRACE2</b> is a simple text-based format for human readability.</p><p>If this variable is set to &quot;1&quot;, &quot;2&quot; or &quot;true&quot; (comparison is case insensitive), trace messages will be printed to stderr.</p>
<p>If the variable is set to an integer value greater than 2 and lower than 10 (strictly) then Git will interpret this value as an open file descriptor and will try to write the trace messages into this file descriptor.</p>
<p>Alternatively, if the variable is set to an absolute path (starting with a <i>/</i> character), Git will interpret this as a file path and will try to append the trace messages to it. If the path already exists and is a directory, the trace messages will be written to files (one per process) in that directory, named according to the last component of the SID and an optional counter (to avoid filename collisions).</p>
<p>In addition, if the variable is set to <b>af_unix:</b>[<i>&lt;socket-type&gt;</i><b>:</b>]<i>&lt;absolute-pathname&gt;</i>, Git will try to open the path as a Unix Domain Socket. The socket type can be either <b>stream</b> or <b>dgram</b>.</p>
<p>Unsetting the variable, or setting it to empty, &quot;0&quot; or &quot;false&quot; (case insensitive) disables trace messages.</p>
<p>See <b>Trace2 documentation</b>[2] for full details.</p> <p><b>GIT_TRACE2_EVENT</b></p>
<p>This setting writes a JSON-based format that is suited for machine interpretation. See <b>GIT_TRACE2</b> for available trace output options and <b>Trace2 documentation</b>[2] for full details.</p>
<p><b>GIT_TRACE2_PERF</b></p>
<p>In addition to the text-based messages available in <b>GIT_TRACE2</b>, this setting writes a column-based format for understanding nesting regions. See <b>GIT_TRACE2</b> for available trace output options and <b>Trace2 documentation</b>[2] for full details.</p>
<p><b>GIT_TRACE_REDACT</b></p>
<p>By default, when tracing is activated, Git redacts the values of cookies, the &quot;Authorization:&quot; header, the &quot;Proxy-Authorization:&quot; header and packfile URIs. Set this Boolean environment variable to false to prevent this redaction.</p>
<p><b>GIT_NO_REPLACE_OBJECTS</b></p>
<p>Setting and exporting this environment variable tells Git to ignore replacement refs and do not replace Git objects.</p>
<p><b>GIT_LITERAL_PATHSPECS</b></p>
<p>Setting this Boolean environment variable to true will cause Git to treat all pathspecs literally, rather than as glob patterns. For example, running <b>GIT_LITERAL_PATHSPECS=1</b> <b>git</b> <b>log</b> <b>--</b> '*.c' will search for commits that touch the path <b>*.c</b>, not any paths that the glob <b>*.c</b> matches. You might want this if you are feeding literal paths to Git (e.g., paths previously given to you by <b>git</b> <b>ls-tree</b>, <b>--raw</b> diff output, etc).</p>
<p><b>GIT_GLOB_PATHSPECS</b></p>
<p>Setting this Boolean environment variable to true will cause Git to treat all pathspecs as glob patterns (aka &quot;glob&quot; magic).</p>
<p><b>GIT_NOGLOB_PATHSPECS</b></p>
<p>Setting this Boolean environment variable to true will cause Git to treat all pathspecs as literal (aka &quot;literal&quot; magic).</p>
<p><b>GIT_ICASE_PATHSPECS</b></p>
<p>Setting this Boolean environment variable to true will cause Git to treat all pathspecs as case-insensitive.</p>
<p><b>GIT_NO_LAZY_FETCH</b></p>
<p>Setting this Boolean environment variable to true tells Git not to lazily fetch missing objects from the promisor remote on demand.</p>
<p><b>GIT_REFLOG_ACTION</b></p>
<p>When a ref is updated, reflog entries are created to keep track of the reason why the ref was updated (which is typically the name of the high-level command that updated the ref), in addition to the old and new values of the ref. A scripted Porcelain command can use set_reflog_action helper function in <b>git-sh-setup</b> to set its name to this variable when it is invoked as the top level command by the end user, to be recorded in the body of the reflog.</p>
<p><b>GIT_REF_PARANOIA</b></p>
<p>If this Boolean environment variable is set to false, ignore broken or badly named refs when iterating over lists of refs. Normally Git will try to include any such refs, which may cause some operations to fail. This is usually preferable, as potentially destructive operations (e.g., <b><a href="/docs/linux/man/1-git-prune/">git-prune</a></b>(1)) are better off aborting rather than ignoring broken refs (and thus considering the history they point to as not worth saving). The default value is <b>1</b> (i.e., be paranoid about detecting and aborting all operations). You should not normally need to set this to <b>0</b>, but it may be useful when trying to salvage data from a corrupted repository.</p>
<p><b>GIT_COMMIT_GRAPH_PARANOIA</b></p>
<p>When loading a commit object from the commit-graph, Git performs an existence check on the object in the object database. This is done to avoid issues with stale commit-graphs that contain references to already-deleted commits, but comes with a performance penalty.</p><p>The default is &quot;false&quot;, which disables the aforementioned behavior. Setting this to &quot;true&quot; enables the existence check so that stale commits will never be returned from the commit-graph at the cost of performance.</p> <p><b>GIT_ALLOW_PROTOCOL</b></p>
<p>If set to a colon-separated list of protocols, behave as if <b>protocol.allow</b> is set to <b>never</b>, and each of the listed protocols has <b>protocol.</b><i>&lt;name&gt;</i><b>.allow</b> set to <b>always</b> (overriding any existing configuration). See the description of <b>protocol.allow</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details.</p>
<p><b>GIT_PROTOCOL_FROM_USER</b></p>
<p>Set this Boolean environment variable to false to prevent protocols used by fetch/push/clone which are configured to the <b>user</b> state. This is useful to restrict recursive submodule initialization from an untrusted repository or for programs which feed potentially-untrusted URLS to git commands. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details.</p>
<p><b>GIT_PROTOCOL</b></p>
<p>For internal use only. Used in handshaking the wire protocol. Contains a colon <i>:</i> separated list of keys with optional values <i>&lt;key&gt;[=&lt;value&gt;]</i>. Presence of unknown keys and values must be ignored.</p><p>Note that servers may need to be configured to allow this variable to pass over some transports. It will be propagated automatically when accessing local repositories (i.e., <b>file://</b> or a filesystem path), as well as over the <b>git://</b> protocol. For git-over-http, it should work automatically in most configurations, but see the discussion in <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1). For git-over-ssh, the ssh server may need to be configured to allow clients to pass this variable (e.g., by using <b>AcceptEnv</b> <b>GIT_PROTOCOL</b> with OpenSSH).</p>
<p>This configuration is optional. If the variable is not propagated, then clients will fall back to the original &quot;v0&quot; protocol (but may miss out on some performance improvements or features). This variable currently only affects clones and fetches; it is not yet used for pushes (but may be in the future).</p> <p><b>GIT_OPTIONAL_LOCKS</b></p>
<p>If this Boolean environment variable is set to false, Git will complete any requested operation without performing any optional sub-operations that require taking a lock. For example, this will prevent <b>git</b> <b>status</b> from refreshing the index as a side effect. This is useful for processes running in the background which do not want to cause lock contention with other operations on the repository. Defaults to <b>1</b>.</p>
<p><b>GIT_REDIRECT_STDIN</b>, <b>GIT_REDIRECT_STDOUT</b>, <b>GIT_REDIRECT_STDERR</b></p>
<p>Windows-only: allow redirecting the standard input/output/error handles to paths specified by the environment variables. This is particularly useful in multi-threaded applications where the canonical way to pass standard handles via <b>CreateProcess</b>() is not an option because it would require the handles to be marked inheritable (and consequently <b>every</b> spawned process would inherit them, possibly blocking regular Git operations). The primary intended use case is to use named pipes for communication (e.g. <b>\\.\pipe\my-git-stdin-123</b>).</p><p>Two special values are supported: <b>off</b> will simply close the corresponding standard handle, and if <b>GIT_REDIRECT_STDERR</b> is <b>2</b>&gt;&amp;1, standard error will be redirected to the same handle as standard output.</p> <p><b>GIT_PRINT_SHA1_ELLIPSIS</b> (deprecated)</p>
<p>If set to <b>yes</b>, print an ellipsis following an (abbreviated) SHA-1 value. This affects indications of detached HEADs (<b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1)) and the raw diff output (<b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1)). Printing an ellipsis in the cases mentioned is no longer considered adequate and support for it is likely to be removed in the foreseeable future (along with the variable).</p>
<p><b>GIT_ADVICE</b></p>
<p>If set to <b>0</b>, then disable all advice messages. These messages are intended to provide hints to human users that may help them get out of problematic situations or take advantage of new features. Users can disable individual messages using the <b>advice.*</b> config keys. These messages may be disruptive to tools that execute Git processes, so this variable is available to disable the messages. (The <b>--no-advice</b> global option is also available, but old Git versions may fail when this option is not understood. The environment variable will be ignored by Git versions that do not understand it.)</p> <h2>DISCUSSION</h2>
<p>More detail on the following is available from the <b>Git concepts chapter of the user-manual</b>[3] and <b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7).</p>
<p>A Git project normally consists of a working directory with a &quot;.git&quot; subdirectory at the top level. The .git directory contains, among other things, a compressed object database representing the complete history of the project, an &quot;index&quot; file which links that history to the current contents of the working tree, and named pointers into that history such as tags and branch heads.</p>
<p>The object database contains objects of three main types: blobs, which hold file data; trees, which point to blobs and other trees to build up directory hierarchies; and commits, which each reference a single tree and some number of parent commits.</p>
<p>The commit, equivalent to what other systems call a &quot;changeset&quot; or &quot;version&quot;, represents a step in the project’s history, and each parent represents an immediately preceding step. Commits with more than one parent represent merges of independent lines of development.</p>
<p>All objects are named by the SHA-1 hash of their contents, normally written as a string of 40 hex digits. Such names are globally unique. The entire history leading up to a commit can be vouched for by signing just that commit. A fourth object type, the tag, is provided for this purpose.</p>
<p>When first created, objects are stored in individual files, but for efficiency may later be compressed together into &quot;pack files&quot;.</p>
<p>Named pointers called refs mark interesting points in history. A ref may contain the SHA-1 name of an object or the name of another ref (the latter is called a &quot;symbolic ref&quot;). Refs with names beginning <b>refs/head/</b> contain the SHA-1 name of the most recent commit (or &quot;head&quot;) of a branch under development. SHA-1 names of tags of interest are stored under <b>refs/tags/</b>. A symbolic ref named <b>HEAD</b> contains the name of the currently checked-out branch.</p>
<p>The index file is initialized with a list of all paths and, for each path, a blob object and a set of attributes. The blob object represents the contents of the file as of the head of the current branch. The attributes (last modified time, size, etc.) are taken from the corresponding file in the working tree. Subsequent changes to the working tree can be found by comparing these attributes. The index may be updated with new content, and new commits may be created from the content stored in the index.</p>
<p>The index is also capable of storing multiple entries (called &quot;stages&quot;) for a given pathname. These stages are used to hold the various unmerged version of a file when a merge is in progress.</p> <h2>SECURITY</h2>
<p>Some configuration options and hook files may cause Git to run arbitrary shell commands. Because configuration and hooks are not copied using <b>git</b> <b>clone</b>, it is generally safe to clone remote repositories with untrusted content, inspect them with <b>git</b> <b>log</b>, and so on.</p>
<p>However, it is not safe to run Git commands in a <b>.git</b> directory (or the working tree that surrounds it) when that <b>.git</b> directory itself comes from an untrusted source. The commands in its config and hooks are executed in the usual way.</p>
<p>By default, Git will refuse to run when the repository is owned by someone other than the user running the command. See the entry for <b>safe.directory</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). While this can help protect you in a multi-user environment, note that you can also acquire untrusted repositories that are owned by you (for example, if you extract a zip file or tarball from an untrusted source). In such cases, you’d need to &quot;sanitize&quot; the untrusted repository first.</p>
<p>If you have an untrusted <b>.git</b> directory, you should first clone it with <b>git</b> <b>clone</b> <b>--no-local</b> to obtain a clean copy. Git does restrict the set of options and hooks that will be run by <b>upload-pack</b>, which handles the server side of a clone or fetch, but beware that the surface area for attack against <b>upload-pack</b> is large, so this does carry some risk. The safest thing is to serve the repository as an unprivileged user (either via <b><a href="/docs/linux/man/1-git-daemon/">git-daemon</a></b>(1), ssh, or using other tools to change user ids). See the discussion in the <b>SECURITY</b> section of <b><a href="/docs/linux/man/1-git-upload-pack/">git-upload-pack</a></b>(1).</p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in the &quot;description&quot; section to get started using Git. The following is probably more detail than necessary for a first-time user.</p>
<p>The <b>Git concepts chapter of the user-manual</b>[3] and <b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7) both provide introductions to the underlying Git architecture.</p>
<p>See <b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7) for an overview of recommended workflows.</p>
<p>See also the <b>howto</b>[4] documents for some useful examples.</p>
<p>The internals are documented in the <b>Git API documentation</b>[5].</p>
<p>Users migrating from CVS may also want to read <b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7).</p> <h2>AUTHORS</h2>
<p>Git was started by Linus Torvalds, and is currently maintained by Junio C Hamano. Numerous contributions have come from the Git mailing list &lt;<b>git@vger.kernel.org</b>[6]&gt;. <b>https://openhub.net/p/git/contributors/summary</b> gives you a more complete list of contributors.</p>
<p>If you have a clone of git.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the Git mailing list &lt;<b>git@vger.kernel.org</b>[6]&gt; where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there. See the list archive at <b>https://lore.kernel.org/git</b> for previous bug reports and other discussions.</p>
<p>Issues which are security relevant should be disclosed privately to the Git Security mailing list &lt;<b>git-security@googlegroups.com</b>[7]&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7), <b><a href="/docs/linux/man/7-gittutorial-2/">gittutorial-2</a></b>(7), <b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7), <b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7), <b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7), <b><a href="/docs/linux/man/7-gitcli/">gitcli</a></b>(7), <b>The Git User’s Manual</b>[1], <b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Git User’s Manual</dd>
</dl>
<p>file:///usr/share/doc/git/html/user-manual.html</p>
<dl> 
<dt> 2.</dt> 
<dd>Trace2 documentation</dd>
</dl>
<p>file:///usr/share/doc/git/html/technical/api-trace2.html</p>
<dl> 
<dt> 3.</dt> 
<dd>Git concepts chapter of the user-manual</dd>
</dl>
<p>file:///usr/share/doc/git/html/user-manual.html#git-concepts</p>
<dl> 
<dt> 4.</dt> 
<dd>howto</dd>
</dl>
<p>file:///usr/share/doc/git/html/howto-index.html</p>
<dl> 
<dt> 5.</dt> 
<dd>Git API documentation</dd>
</dl>
<p>file:///usr/share/doc/git/html/technical/api-index.html</p>
<dl> 
<dt> 6.</dt> 
<dd>git@vger.kernel.org</dd>
</dl>
<p>mailto:git@vger.kernel.org</p>
<dl> 
<dt> 7.</dt> 
<dd>git-security@googlegroups.com</dd>
</dl>
<p>mailto:git-security@googlegroups.com</p>
