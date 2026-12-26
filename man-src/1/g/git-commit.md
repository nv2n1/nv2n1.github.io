---

title: "git-commit(1)"
name: "git-commit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-commit/"
description: "git-commit – Record changes to the repository"
---

<p>git-commit – Record changes to the repository</p> <h2>SYNOPSIS</h2>
<pre><code>git commit [-a | --interactive | --patch] [-s] [-v] [-u[&lt;mode&gt;]] [--amend]
           [--dry-run] [(-c | -C | --squash) &lt;commit&gt; | --fixup [(amend|reword):]&lt;commit&gt;]
           [-F &lt;file&gt; | -m &lt;msg&gt;] [--reset-author] [--allow-empty]
           [--allow-empty-message] [--no-verify] [-e] [--author=&lt;author&gt;]
           [--date=&lt;date&gt;] [--cleanup=&lt;mode&gt;] [--[no-]status]
           [-i | -o] [--pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]]
           [(--trailer &lt;token&gt;[(=|:)&lt;value&gt;])...] [-S[&lt;keyid&gt;]]
           [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new commit containing the current contents of the index and the given log message describing the changes. The new commit is a direct child of HEAD, usually the tip of the current branch, and the branch is updated to point to it (unless no branch is associated with the working tree, in which case <b>HEAD</b> is &quot;detached&quot; as described in <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1)).</p>
<p>The content to be committed can be specified in several ways:</p>

<p>1.by using <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) to incrementally &quot;add&quot; changes to the index before using the <b>commit</b> command (Note: even modified files must be &quot;added&quot;);</p>

<p>2.by using <b><a href="/docs/linux/man/1-git-rm/">git-rm</a></b>(1) to remove files from the working tree and the index, again before using the <b>commit</b> command;</p>

<p>3.by listing files as arguments to the <b>commit</b> command (without <b>--interactive</b> or <b>--patch</b> switch), in which case the commit will ignore changes staged in the index, and instead record the current content of the listed files (which must already be known to Git);</p>

<p>4.by using the <b>-a</b> switch with the <b>commit</b> command to automatically &quot;add&quot; changes from all known files (i.e. all files that are already listed in the index) and to automatically &quot;rm&quot; files in the index that have been removed from the working tree, and then perform the actual commit;</p>

<p>5.by using the <b>--interactive</b> or <b>--patch</b> switches with the <b>commit</b> command to decide one by one which files or hunks should be part of the commit in addition to contents in the index, before finalizing the operation. See the “Interactive Mode” section of <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) to learn how to operate these modes.</p>
<p>The <b>--dry-run</b> option can be used to obtain a summary of what is included by any of the above for the next commit by giving the same set of parameters (options and paths).</p>
<p>If you make a commit and then find a mistake immediately after that, you can recover from it with <b>git</b> <b>reset</b>.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Automatically stage files that have been modified and deleted, but new files you have not told Git about are not affected.</p>
<p><b>-p</b>, <b>--patch</b></p>
<p>Use the interactive patch selection interface to choose which changes to commit. See <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) for details.</p>
<p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident).</p>
<p><b>--inter-hunk-context=</b><i>&lt;n&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>-C</b> <i>&lt;commit&gt;</i>, <b>--reuse-message=</b><i>&lt;commit&gt;</i></p>
<p>Take an existing <i>&lt;commit&gt;</i> object, and reuse the log message and the authorship information (including the timestamp) when creating the commit.</p>
<p><b>-c</b> <i>&lt;commit&gt;</i>, <b>--reedit-message=</b><i>&lt;commit&gt;</i></p>
<p>Like <b>-C</b>, but with <b>-c</b> the editor is invoked, so that the user can further edit the commit message.</p>
<p><b>--fixup=</b>[(<b>amend</b>|<b>reword</b>)<b>:</b>]<i>&lt;commit&gt;</i></p>
<p>Create a new commit which &quot;fixes up&quot; <i>&lt;commit&gt;</i> when applied with <b>git</b> <b>rebase</b> <b>--autosquash</b>. Plain <b>--fixup=</b><i>&lt;commit&gt;</i> creates a &quot;fixup!&quot; commit which changes the content of <i>&lt;commit&gt;</i> but leaves its log message untouched. <b>--fixup=amend:</b><i>&lt;commit&gt;</i> is similar but creates an &quot;amend!&quot; commit which also replaces the log message of <i>&lt;commit&gt;</i> with the log message of the &quot;amend!&quot; commit. <b>--fixup=reword:</b><i>&lt;commit&gt;</i> creates an &quot;amend!&quot; commit which replaces the log message of <i>&lt;commit&gt;</i> with its own log message but makes no changes to the content of <i>&lt;commit&gt;</i>.</p><p>The commit created by plain <b>--fixup=</b><i>&lt;commit&gt;</i> has a title composed of &quot;fixup!&quot; followed by the title of <i>&lt;commit&gt;</i>, and is recognized specially by <b>git</b> <b>rebase</b> <b>--autosquash</b>. The <b>-m</b> option may be used to supplement the log message of the created commit, but the additional commentary will be thrown away once the &quot;fixup!&quot; commit is squashed into <i>&lt;commit&gt;</i> by <b>git</b> <b>rebase</b> <b>--autosquash</b>.</p>
<p>The commit created by <b>--fixup=amend:</b><i>&lt;commit&gt;</i> is similar but its title is instead prefixed with &quot;amend!&quot;. The log message of <i>&lt;commit&gt;</i> is copied into the log message of the &quot;amend!&quot; commit and opened in an editor so it can be refined. When <b>git</b> <b>rebase</b> <b>--autosquash</b> squashes the &quot;amend!&quot; commit into <i>&lt;commit&gt;</i>, the log message of <i>&lt;commit&gt;</i> is replaced by the refined log message from the &quot;amend!&quot; commit. It is an error for the &quot;amend!&quot; commit’s log message to be empty unless <b>--allow-empty-message</b> is specified.</p>
<p><b>--fixup=reword:</b><i>&lt;commit&gt;</i> is shorthand for <b>--fixup=amend:</b><i>&lt;commit&gt;</i> <b>--only</b>. It creates an &quot;amend!&quot; commit with only a log message (ignoring any changes staged in the index). When squashed by <b>git</b> <b>rebase</b> <b>--autosquash</b>, it replaces the log message of <i>&lt;commit&gt;</i> without making any other changes.</p>
<p>Neither &quot;fixup!&quot; nor &quot;amend!&quot; commits change authorship of <i>&lt;commit&gt;</i> when applied by <b>git</b> <b>rebase</b> <b>--autosquash</b>. See <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) for details.</p> <p><b>--squash=</b><i>&lt;commit&gt;</i></p>
<p>Construct a commit message for use with <b>git</b> <b>rebase</b> <b>--autosquash</b>. The commit message title is taken from the specified commit with a prefix of &quot;squash! &quot;. Can be used with additional commit message options (<b>-m</b>/<b>-c</b>/<b>-C</b>/<b>-F</b>). See <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) for details.</p>
<p><b>--reset-author</b></p>
<p>When used with <b>-C</b>/<b>-c</b>/<b>--amend</b> options, or when committing after a conflicting cherry-pick, declare that the authorship of the resulting commit now belongs to the committer. This also renews the author timestamp.</p>
<p><b>--short</b></p>
<p>When doing a dry-run, give the output in the short-format. See <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) for details. Implies <b>--dry-run</b>.</p>
<p><b>--branch</b></p>
<p>Show the branch and tracking info even in short-format. See <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) for details.</p>
<p><b>--porcelain</b></p>
<p>When doing a dry-run, give the output in a porcelain-ready format. See <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) for details. Implies <b>--dry-run</b>.</p>
<p><b>--long</b></p>
<p>When doing a dry-run, give the output in the long-format. This is the default output of <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1). Implies <b>--dry-run</b>.</p>
<p><b>-z</b>, <b>--null</b></p>
<p>When showing <b>short</b> or <b>porcelain</b> <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) output, print the filename verbatim and terminate the entries with <i>NUL</i>, instead of <i>LF</i>. If no format is given, implies the <b>--porcelain</b> output format. Without the <b>-z</b> option, filenames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>-F</b> <i>&lt;file&gt;</i>, <b>--file=</b><i>&lt;file&gt;</i></p>
<p>Take the commit message from <i>&lt;file&gt;</i>. Use <i>-</i> to read the message from the standard input.</p>
<p><b>--author=</b><i>&lt;author&gt;</i></p>
<p>Override the commit author. Specify an explicit author using the standard <b>A</b> <b>U</b> <b>Thor</b> &lt;author@example.com&gt; format. Otherwise <i>&lt;author&gt;</i> is assumed to be a pattern and is used to search for an existing commit by that author (i.e. <b>git</b> <b>rev-list</b> <b>--all</b> <b>-i</b> <b>--author=</b><i>&lt;author&gt;</i>); the commit author is then copied from the first such commit found.</p>
<p><b>--date=</b><i>&lt;date&gt;</i></p>
<p>Override the author date used in the commit.</p>
<p><b>-m</b> <i>&lt;msg&gt;</i>, <b>--message=</b><i>&lt;msg&gt;</i></p>
<p>Use <i>&lt;msg&gt;</i> as the commit message. If multiple <b>-m</b> options are given, their values are concatenated as separate paragraphs.</p><p>The <b>-m</b> option is mutually exclusive with <b>-c</b>, <b>-C</b>, and <b>-F</b>.</p> <p><b>-t</b> <i>&lt;file&gt;</i>, <b>--template=</b><i>&lt;file&gt;</i></p>
<p>When editing the commit message, start the editor with the contents in <i>&lt;file&gt;</i>. The <b>commit.template</b> configuration variable is often used to give this option implicitly to the command. This mechanism can be used by projects that want to guide participants with some hints on what to write in the message in what order. If the user exits the editor without editing the message, the commit is aborted. This has no effect when a message is given by other means, e.g. with the <b>-m</b> or <b>-F</b> options.</p>
<p><b>-s</b>, <b>--signoff</b>, <b>--no-signoff</b></p>
<p>Add a <b>Signed-off-by</b> trailer by the committer at the end of the commit log message. The meaning of a signoff depends on the project to which you’re committing. For example, it may certify that the committer has the rights to submit the work under the project’s license or agrees to some contributor representation, such as a Developer Certificate of Origin. (See <b>https://developercertificate.org</b> for the one used by the Linux kernel and Git projects.) Consult the documentation or leadership of the project to which you’re contributing to understand how the signoffs are used in that project.</p><p>The <b>--no-signoff</b> option can be used to countermand an earlier <b>--signoff</b> option on the command line.</p>
<p>Git does not (and will not) have a configuration variable to enable the <b>--signoff</b> command line option by default; see the <b>commit.signoff</b> entry in <b><a href="/docs/linux/man/7-gitfaq/">gitfaq</a></b>(7) for more details.</p> <p><b>--trailer</b> <i>&lt;token&gt;</i>[(<b>=</b>|<b>:</b>)<i>&lt;value&gt;</i>]</p>
<p>Specify a (<i>&lt;token&gt;</i>, <i>&lt;value&gt;</i>) pair that should be applied as a trailer. (e.g. <b>git</b> <b>commit</b> <b>--trailer</b> &quot;Signed-off-by:C <b>O</b> <b>Mitter</b> <b>\</b> &lt;committer@example.com&gt;&quot; <b>--trailer</b> &quot;Helped-by:C <b>O</b> <b>Mitter</b> <b>\</b> &lt;committer@example.com&gt;&quot; will add the <b>Signed-off-by</b> trailer and the <b>Helped-by</b> trailer to the commit message.) The <b>trailer.*</b> configuration variables (<b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)) can be used to define if a duplicated trailer is omitted, where in the run of trailers each trailer would appear, and other details.</p>
<p><b>-n</b>, <b>--verify</b>, <b>--no-verify</b></p>
<p>Bypass the <b>pre-commit</b> and <b>commit-msg</b> hooks. See also <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p>
<p><b>--allow-empty</b></p>
<p>Usually recording a commit that has the exact same tree as its sole parent commit is a mistake, and the command prevents you from making such a commit. This option bypasses the safety, and is primarily for use by foreign SCM interface scripts.</p>
<p><b>--allow-empty-message</b></p>
<p>Create a commit with an empty commit message without using plumbing commands like <b><a href="/docs/linux/man/1-git-commit-tree/">git-commit-tree</a></b>(1). Like <b>--allow-empty</b>, this command is primarily for use by foreign SCM interface scripts.</p>
<p><b>--cleanup=</b><i>&lt;mode&gt;</i></p>
<p>Determine how the supplied commit message should be cleaned up before committing. The <i>&lt;mode&gt;</i> can be <b>strip</b>, <b>whitespace</b>, <b>verbatim</b>, <b>scissors</b> or <b>default</b>.</p><p><b>strip</b></p>
<p>Strip leading and trailing empty lines, trailing whitespace, commentary and collapse consecutive empty lines.</p>
<p><b>whitespace</b></p>
<p>Same as <b>strip</b> except #commentary is not removed.</p>
<p><b>verbatim</b></p>
<p>Do not change the message at all.</p>
<p><b>scissors</b></p>
<p>Same as <b>whitespace</b> except that everything from (and including) the line found below is truncated, if the message is to be edited. &quot;#&quot; can be customized with <b>core.commentChar</b>.</p> <pre># ------------------------ &gt;8 ------------------------</pre> <p><b>default</b></p>
<p>Same as <b>strip</b> if the message is to be edited. Otherwise <b>whitespace</b>.</p>
<p>The default can be changed by the <b>commit.cleanup</b> configuration variable (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <p><b>-e</b>, <b>--edit</b></p>
<p>Let the user further edit the message taken from <i>&lt;file&gt;</i> with <b>-F</b> <i>&lt;file&gt;</i>, command line with <b>-m</b> <i>&lt;message&gt;</i>, and from <i>&lt;commit&gt;</i> with <b>-C</b> <i>&lt;commit&gt;</i>.</p>
<p><b>--no-edit</b></p>
<p>Use the selected commit message without launching an editor. For example, <b>git</b> <b>commit</b> <b>--amend</b> <b>--no-edit</b> amends a commit without changing its commit message.</p>
<p><b>--amend</b></p>
<p>Replace the tip of the current branch by creating a new commit. The recorded tree is prepared as usual (including the effect of the <b>-i</b> and <b>-o</b> options and explicit pathspec), and the message from the original commit is used as the starting point, instead of an empty message, when no other message is specified from the command line via options such as <b>-m</b>, <b>-F</b>, <b>-c</b>, etc. The new commit has the same parents and author as the current one (the <b>--reset-author</b> option can countermand this).</p><p>It is a rough equivalent for:</p>
 <pre>        $ git reset --soft HEAD^
        $ ... do something else to come up with the right tree ...
        $ git commit -c ORIG_HEAD</pre> <p>but can be used to amend a merge commit.</p>
<p>You should understand the implications of rewriting history if you amend a commit that has already been published. (See the &quot;RECOVERING FROM UPSTREAM REBASE&quot; section in <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1).)</p> <p><b>--no-post-rewrite</b></p>
<p>Bypass the <b>post-rewrite</b> hook.</p>
<p><b>-i</b>, <b>--include</b></p>
<p>Before making a commit out of staged contents so far, stage the contents of paths given on the command line as well. This is usually not what you want unless you are concluding a conflicted merge.</p>
<p><b>-o</b>, <b>--only</b></p>
<p>Make a commit by taking the updated working tree contents of the paths specified on the command line, disregarding any contents that have been staged for other paths. This is the default mode of operation of <b>git</b> <b>commit</b> if any paths are given on the command line, in which case this option can be omitted. If this option is specified together with <b>--amend</b>, then no paths need to be specified, which can be used to amend the last commit without committing changes that have already been staged. If used together with <b>--allow-empty</b> paths are also not required, and an empty commit will be created.</p>
<p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>Pass pathspec in <i>&lt;file&gt;</i> instead of commandline args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by <i>LF</i> or <i>CR</i>/<i>LF</i>. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p>
<p><b>--pathspec-file-nul</b></p>
<p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with <i>NUL</i> character and all other characters are taken literally (including newlines and quotes).</p>
<p><b>-u</b>[<i>&lt;mode&gt;</i>], <b>--untracked-files</b>[<b>=</b><i>&lt;mode&gt;</i>]</p>
<p>Show untracked files.</p><p>The <i>&lt;mode&gt;</i> parameter is optional (defaults to <b>all</b>), and is used to specify the handling of untracked files; when <b>-u</b> is not used, the default is <b>normal</b>, i.e. show untracked files and directories.</p>
<p>The possible options are:</p>
<p><b>no</b></p>
<p>Show no untracked files</p>
<p><b>normal</b></p>
<p>Shows untracked files and directories</p>
<p><b>all</b></p>
<p>Also shows individual files in untracked directories.</p>
<p>All usual spellings for Boolean value <b>true</b> are taken as <b>normal</b> and <b>false</b> as <b>no</b>. The default can be changed using the <b>status.showUntrackedFiles</b> configuration variable documented in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Show unified diff between the <b>HEAD</b> commit and what would be committed at the bottom of the commit message template to help the user describe the commit by reminding what changes the commit has. Note that this diff output doesn’t have its lines prefixed with #. This diff will not be a part of the commit message. See the <b>commit.verbose</b> configuration variable in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p><p>If specified twice, show in addition the unified diff between what would be committed and the worktree files, i.e. the unstaged changes to tracked files.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress commit summary message.</p>
<p><b>--dry-run</b></p>
<p>Do not create a commit, but show a list of paths that are to be committed, paths with local changes that will be left uncommitted and paths that are untracked.</p>
<p><b>--status</b></p>
<p>Include the output of <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) in the commit message template when using an editor to prepare the commit message. Defaults to on, but can be used to override configuration variable <b>commit.status</b>.</p>
<p><b>--no-status</b></p>
<p>Do not include the output of <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) in the commit message template when using an editor to prepare the default commit message.</p>
<p><b>-S</b>[<i>&lt;key-id&gt;</i>], <b>--gpg-sign</b>[<b>=</b><i>&lt;key-id&gt;</i>], <b>--no-gpg-sign</b></p>
<p>GPG-sign commits. The <i>&lt;key-id&gt;</i> is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p><b>--</b></p>
<p>Do not interpret any more arguments as options.</p>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>When <i>&lt;pathspec&gt;</i> is given on the command line, commit the contents of the files that match the pathspec without recording the changes already added to the index. The contents of these files are also staged for the next commit on top of what have been staged before.</p><p>For more details, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>EXAMPLES</h2>
<p>When recording your own work, the contents of modified files in your working tree are temporarily stored to a staging area called the &quot;index&quot; with <b>git</b> <b>add</b>. A file can be reverted back, only in the index but not in the working tree, to that of the last commit with <b>git</b> <b>restore</b> <b>--staged</b> <i>&lt;file&gt;</i>, which effectively reverts <b>git</b> <b>add</b> and prevents the changes to this file from participating in the next commit. After building the state to be committed incrementally with these commands, <b>git</b> <b>commit</b> (without any pathname parameter) is used to record what has been staged so far. This is the most basic form of the command. An example:</p>
 <pre>$ edit hello.c
$ git rm goodbye.c
$ git add hello.c
$ git commit</pre> 
<p>Instead of staging files after each individual change, you can tell <b>git</b> <b>commit</b> to notice the changes to the files whose contents are tracked in your working tree and do corresponding <b>git</b> <b>add</b> and <b>git</b> <b>rm</b> for you. That is, this example does the same as the earlier example if there is no other change in your working tree:</p>
 <pre>$ edit hello.c
$ rm goodbye.c
$ git commit -a</pre> 
<p>The command <b>git</b> <b>commit</b> <b>-a</b> first looks at your working tree, notices that you have modified <b>hello.c</b> and removed <b>goodbye.c</b>, and performs necessary <b>git</b> <b>add</b> and <b>git</b> <b>rm</b> for you.</p>
<p>After staging changes to many files, you can alter the order the changes are recorded in, by giving pathnames to <b>git</b> <b>commit</b>. When pathnames are given, the command makes a commit that only records the changes made to the named paths:</p>
 <pre>$ edit hello.c hello.h
$ git add hello.c hello.h
$ edit Makefile
$ git commit Makefile</pre> 
<p>This makes a commit that records the modification to <b>Makefile</b>. The changes staged for <b>hello.c</b> and <b>hello.h</b> are not included in the resulting commit. However, their changes are not lost — they are still staged and merely held back. After the above sequence, if you do:</p>
 <pre>$ git commit</pre> 
<p>this second commit would record the changes to <b>hello.c</b> and <b>hello.h</b> as expected.</p>
<p>After a merge (initiated by <b>git</b> <b>merge</b> or <b>git</b> <b>pull</b>) stops because of conflicts, cleanly merged paths are already staged to be committed for you, and paths that conflicted are left in unmerged state. You would have to first check which paths are conflicting with <b>git</b> <b>status</b> and after fixing them manually in your working tree, you would stage the result as usual with <b>git</b> <b>add</b>:</p>
 <pre>$ git status | grep unmerged
unmerged: hello.c
$ edit hello.c
$ git add hello.c</pre> 
<p>After resolving conflicts and staging the result, <b>git</b> <b>ls-files</b> <b>-u</b> would stop mentioning the conflicted path. When you are done, run <b>git</b> <b>commit</b> to finally record the merge:</p>
 <pre>$ git commit</pre> 
<p>As with the case to record your own changes, you can use <b>-a</b> option to save typing. One difference is that during a merge resolution, you cannot use <b>git</b> <b>commit</b> with pathnames to alter the order the changes are committed, because the merge should be recorded as a single commit. In fact, the command refuses to run when given pathnames (but see <b>-i</b> option).</p> <h2>COMMIT INFORMATION</h2>
<p>Author and committer information is taken from the following environment variables, if set:</p>

<p>•<b>GIT_AUTHOR_NAME</b></p>

<p>•<b>GIT_AUTHOR_EMAIL</b></p>

<p>•<b>GIT_AUTHOR_DATE</b></p>

<p>•<b>GIT_COMMITTER_NAME</b></p>

<p>•<b>GIT_COMMITTER_EMAIL</b></p>

<p>•<b>GIT_COMMITTER_DATE</b></p>
<p>(nb &quot;&lt;&quot;, &quot;&gt;&quot; and &quot;\n&quot;s are stripped)</p>
<p>The author and committer names are by convention some form of a personal name (that is, the name by which other humans refer to you), although Git does not enforce or require any particular form. Arbitrary Unicode may be used, subject to the constraints listed above. This name has no effect on authentication; for that, see the <b>credential.username</b> variable in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>In case (some of) these environment variables are not set, the information is taken from the configuration items <b>user.name</b> and <b>user.email</b>, or, if not present, the environment variable <b>EMAIL</b>, or, if that is not set, system user name and the hostname used for outgoing mail (taken from <b>/etc/mailname</b> and falling back to the fully qualified hostname when that file does not exist).</p>
<p>The <b>author.name</b> and <b>committer.name</b> and their corresponding email options override <b>user.name</b> and <b>user.email</b> if set and are overridden themselves by the environment variables.</p>
<p>The typical usage is to set just the <b>user.name</b> and <b>user.email</b> variables; the other options are provided for more complex use cases.</p> <h2>DATE FORMATS</h2>
<p>The <b>GIT_AUTHOR_DATE</b> and <b>GIT_COMMITTER_DATE</b> environment variables support the following date formats:</p>
<p>Git internal format</p>
<p>It is <i>&lt;unix-timestamp&gt;</i> <i>&lt;time-zone-offset&gt;</i>, where <i>&lt;unix-timestamp&gt;</i> is the number of seconds since the UNIX epoch. <i>&lt;time-zone-offset&gt;</i> is a positive or negative offset from UTC. For example CET (which is 1 hour ahead of UTC) is <b>+0100</b>.</p><p>It is safer to prepend the <i>&lt;unix-timestamp&gt;</i> with <b>@</b> (e.g., <b>@0</b> <b>+0000</b>), which forces Git to interpret it as a raw timestamp. This is required for values less than 100,000,000 (which have fewer than 9 digits) to avoid confusion with other date formats like <b>YYYYMMDD</b>.</p> <p>RFC 2822</p>
<p>The standard date format as described by RFC 2822, for example <b>Thu</b>, <b>07</b> <b>Apr</b> <b>2005</b> <b>22:13:13</b> <b>+0200</b>.</p>
<p>ISO 8601</p>
<p>Time and date specified by the ISO 8601 standard, for example <b>2005-04-07T22:13:13</b>. The parser accepts a space instead of the <b>T</b> character as well. Fractional parts of a second will be ignored, for example <b>2005-04-07T22:13:13.019</b> will be treated as <b>2005-04-07T22:13:13</b>.</p>
<p><br/>
<b>Note</b>
<br/>
In addition, the date part is accepted in the following formats: <b>YYYY.MM.DD</b>, <b>MM/DD/YYYY</b> and <b>DD.MM.YYYY</b>.</p> <p>In addition to recognizing all date formats above, the <b>--date</b> option will also try to make sense of other, more human-centric date formats, such as relative dates like &quot;yesterday&quot; or &quot;last Friday at noon&quot;.</p> <h2>DISCUSSION</h2>
<p>Though not required, it’s a good idea to begin the commit message with a single short (no more than 50 characters) line summarizing the change, followed by a blank line and then a more thorough description. The text up to the first blank line in a commit message is treated as the commit title, and that title is used throughout Git. For example, <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) turns a commit into email, and it uses the title on the Subject line and the rest of the commit in the body.</p>
<p>Git is to some extent character encoding agnostic.</p>

<p>•The contents of the blob objects are uninterpreted sequences of bytes. There is no encoding translation at the core level.</p>

<p>•Path names are encoded in UTF-8 normalization form C. This applies to tree objects, the index file, ref names, as well as path names in command line arguments, environment variables and config files (<b>.git/config</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5), <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) and <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5)).</p><p>Note that Git at the core level treats path names simply as sequences of non-NUL bytes, there are no path name encoding conversions (except on Mac and Windows). Therefore, using non-ASCII path names will mostly work even on platforms and file systems that use legacy extended ASCII encodings. However, repositories created on such systems will not work properly on UTF-8-based systems (e.g. Linux, Mac, Windows) and vice versa. Additionally, many Git-based tools simply assume path names to be UTF-8 and will fail to display other encodings correctly.</p> 
<p>•Commit log messages are typically encoded in UTF-8, but other extended ASCII encodings are also supported. This includes ISO-8859-x, CP125x and many others, but <i>not</i> UTF-16/32, EBCDIC and CJK multi-byte encodings (GBK, Shift-JIS, Big5, EUC-x, CP9xx etc.).</p>
<p>Although we encourage that the commit log messages are encoded in UTF-8, both the core and Git Porcelain are designed not to force UTF-8 on projects. If all participants of a particular project find it more convenient to use legacy encodings, Git does not forbid it. However, there are a few things to keep in mind.</p>

<p>1.<b>git</b> <b>commit</b> and <b>git</b> <b>commit-tree</b> issue a warning if the commit log message given to it does not look like a valid UTF-8 string, unless you explicitly say your project uses a legacy encoding. The way to say this is to have <b>i18n.commitEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        commitEncoding = ISO-8859-1</pre> <p>Commit objects created with the above setting record the value of <b>i18n.commitEncoding</b> in their <b>encoding</b> header. This is to help other people who look at them later. Lack of this header implies that the commit log message is encoded in UTF-8.</p> 
<p>2.<b>git</b> <b>log</b>, <b>git</b> <b>show</b>, <b>git</b> <b>blame</b> and friends look at the <b>encoding</b> header of a commit object, and try to re-code the log message into UTF-8 unless otherwise specified. You can specify the desired output encoding with <b>i18n.logOutputEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        logOutputEncoding = ISO-8859-1</pre> <p>If you do not have this configuration variable, the value of <b>i18n.commitEncoding</b> is used instead.</p> <p>Note that we deliberately chose not to re-code the commit log message when a commit is made to force UTF-8 at the commit object level, because re-coding to UTF-8 is not necessarily a reversible operation.</p> <h2>ENVIRONMENT AND CONFIGURATION VARIABLES</h2>
<p>The editor used to edit the commit log message will be chosen from the <b>GIT_EDITOR</b> environment variable, the <b>core.editor</b> configuration variable, the <b>VISUAL</b> environment variable, or the <b>EDITOR</b> environment variable (in that order). See <b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1) for details.</p>
<p>Everything above this line in this section isn’t included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content that follows is the same as what’s found there:</p>
<p><b>commit.cleanup</b></p>
<p>This setting overrides the default of the <b>--cleanup</b> option in <b>git</b> <b>commit</b>. Changing the default can be useful when you always want to keep lines that begin with the comment character (<b>core.commentChar</b>, default #) in your log message, in which case you would do <b>git</b> <b>config</b> <b>commit.cleanup</b> <b>whitespace</b> (note that you will have to remove the help lines that begin with the comment character in the commit log template yourself, if you do this).</p>
<p><b>commit.gpgSign</b></p>
<p>A boolean to specify whether all commits should be GPG signed. Use of this option when doing operations such as rebase can result in a large number of commits being signed. It may be convenient to use an agent to avoid typing your GPG passphrase several times.</p>
<p><b>commit.status</b></p>
<p>A boolean to enable/disable inclusion of status information in the commit message template when using an editor to prepare the commit message. Defaults to <b>true</b>.</p>
<p><b>commit.template</b></p>
<p>Specify the pathname of a file to use as the template for new commit messages.</p>
<p><b>commit.verbose</b></p>
<p>A boolean or int to specify the level of verbosity with <b>git</b> <b>commit</b>.</p> <h2>HOOKS</h2>
<p>This command can run <b>commit-msg</b>, <b>prepare-commit-msg</b>, <b>pre-commit</b>, <b>post-commit</b> and <b>post-rewrite</b> hooks. See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for more information.</p> <h2>FILES</h2>
<p><b>$GIT_DIR/COMMIT_EDITMSG</b></p>
<p>This file contains the commit message of a commit in progress. If <b>git</b> <b>commit</b> exits due to an error before creating a commit, any commit message that has been provided by the user (e.g., in an editor session) will be available in this file, but will be overwritten by the next invocation of <b>git</b> <b>commit</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1), <b><a href="/docs/linux/man/1-git-rm/">git-rm</a></b>(1), <b><a href="/docs/linux/man/1-git-mv/">git-mv</a></b>(1), <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1), <b><a href="/docs/linux/man/1-git-commit-tree/">git-commit-tree</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
