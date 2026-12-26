---

title: "git-worktree(1)"
name: "git-worktree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-worktree/"
description: "git-worktree – Manage multiple working trees"
---

<p>git-worktree – Manage multiple working trees</p> <h2>SYNOPSIS</h2>
<pre><code>git worktree add [-f] [--detach] [--checkout] [--lock [--reason &lt;string&gt;]]
                 [--orphan] [(-b | -B) &lt;new-branch&gt;] &lt;path&gt; [&lt;commit-ish&gt;]
git worktree list [-v | --porcelain [-z]]
git worktree lock [--reason &lt;string&gt;] &lt;worktree&gt;
git worktree move &lt;worktree&gt; &lt;new-path&gt;
git worktree prune [-n] [-v] [--expire &lt;expire&gt;]
git worktree remove [-f] &lt;worktree&gt;
git worktree repair [&lt;path&gt;...]
git worktree unlock &lt;worktree&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Manage multiple working trees attached to the same repository.</p>
<p>A git repository can support multiple working trees, allowing you to check out more than one branch at a time. With <b>git</b> <b>worktree</b> <b>add</b> a new working tree is associated with the repository, along with additional metadata that differentiates that working tree from others in the same repository. The working tree, along with this metadata, is called a &quot;worktree&quot;.</p>
<p>This new worktree is called a &quot;linked worktree&quot; as opposed to the &quot;main worktree&quot; prepared by <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1) or <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1). A repository has one main worktree (if it’s not a bare repository) and zero or more linked worktrees. When you are done with a linked worktree, remove it with <b>git</b> <b>worktree</b> <b>remove</b>.</p>
<p>In its simplest form, <b>git</b> <b>worktree</b> <b>add</b> <i>&lt;path&gt;</i> automatically creates a new branch whose name is the final component of <i>&lt;path&gt;</i>, which is convenient if you plan to work on a new topic. For instance, <b>git</b> <b>worktree</b> <b>add</b> <b>..</b><b>/hotfix</b> creates new branch <b>hotfix</b> and checks it out at path <b>..</b><b>/hotfix</b>. To instead work on an existing branch in a new worktree, use <b>git</b> <b>worktree</b> <b>add</b> <i>&lt;path&gt;</i> <i>&lt;branch&gt;</i>. On the other hand, if you just plan to make some experimental changes or do testing without disturbing existing development, it is often convenient to create a <i>throwaway</i> worktree not associated with any branch. For instance, <b>git</b> <b>worktree</b> <b>add</b> <b>-d</b> <i>&lt;path&gt;</i> creates a new worktree with a detached <b>HEAD</b> at the same commit as the current branch.</p>
<p>If a working tree is deleted without using <b>git</b> <b>worktree</b> <b>remove</b>, then its associated administrative files, which reside in the repository (see &quot;DETAILS&quot; below), will eventually be removed automatically (see <b>gc.worktreePruneExpire</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), or you can run <b>git</b> <b>worktree</b> <b>prune</b> in the main or any linked worktree to clean up any stale administrative files.</p>
<p>If the working tree for a linked worktree is stored on a portable device or network share which is not always mounted, you can prevent its administrative files from being pruned by issuing the <b>git</b> <b>worktree</b> <b>lock</b> command, optionally specifying <b>--reason</b> to explain why the worktree is locked.</p> <h2>COMMANDS</h2>
<p><b>add</b> <i>&lt;path&gt;</i> [<i>&lt;commit-ish&gt;</i>]</p>
<p>Create a worktree at <i>&lt;path&gt;</i> and checkout <i>&lt;commit-ish&gt;</i> into it. The new worktree is linked to the current repository, sharing everything except per-worktree files such as <b>HEAD</b>, <b>index</b>, etc. As a convenience, <i>&lt;commit-ish&gt;</i> may be a bare &quot;<b>-</b>&quot;, which is synonymous with <b>@</b>{-1}.</p><p>If <i>&lt;commit-ish&gt;</i> is a branch name (call it <i>&lt;branch&gt;</i>) and is not found, and neither <b>-b</b> nor <b>-B</b> nor <b>--detach</b> are used, but there does exist a tracking branch in exactly one remote (call it <i>&lt;remote&gt;</i>) with a matching name, treat as equivalent to:</p>
 <pre>$ git worktree add --track -b &lt;branch&gt; &lt;path&gt; &lt;remote&gt;/&lt;branch&gt;</pre> <p>If the branch exists in multiple remotes and one of them is named by the <b>checkout.defaultRemote</b> configuration variable, we’ll use that one for the purposes of disambiguation, even if the <i>&lt;branch&gt;</i> isn’t unique across all remotes. Set it to e.g. <b>checkout.defaultRemote=origin</b> to always checkout remote branches from there if <i>&lt;branch&gt;</i> is ambiguous but exists on the <b>origin</b> remote. See also <b>checkout.defaultRemote</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>If <i>&lt;commit-ish&gt;</i> is omitted and neither <b>-b</b> nor <b>-B</b> nor <b>--detach</b> used, then, as a convenience, the new worktree is associated with a branch (call it <i>&lt;branch&gt;</i>) named after <b>$</b>(<b>basename</b> <i>&lt;path&gt;</i>). If <i>&lt;branch&gt;</i> doesn’t exist, a new branch based on <b>HEAD</b> is automatically created as if <b>-b</b> <i>&lt;branch&gt;</i> was given. If <i>&lt;branch&gt;</i> does exist, it will be checked out in the new worktree, if it’s not checked out anywhere else, otherwise the command will refuse to create the worktree (unless <b>--force</b> is used).</p>
<p>If <i>&lt;commit-ish&gt;</i> is omitted, neither <b>--detach</b>, or <b>--orphan</b> is used, and there are no valid local branches (or remote branches if <b>--guess-remote</b> is specified) then, as a convenience, the new worktree is associated with a new unborn branch named <i>&lt;branch&gt;</i> (after <b>$</b>(<b>basename</b> <i>&lt;path&gt;</i>) if neither <b>-b</b> or <b>-B</b> is used) as if <b>--orphan</b> was passed to the command. In the event the repository has a remote and <b>--guess-remote</b> is used, but no remote or local branches exist, then the command fails with a warning reminding the user to fetch from their remote first (or override by using <b>-f</b>/<b>--force</b>).</p> <p><b>list</b></p>
<p>List details of each worktree. The main worktree is listed first, followed by each of the linked worktrees. The output details include whether the worktree is bare, the revision currently checked out, the branch currently checked out (or &quot;detached HEAD&quot; if none), &quot;locked&quot; if the worktree is locked, &quot;prunable&quot; if the worktree can be pruned by the <b>prune</b> command.</p>
<p><b>lock</b></p>
<p>If a worktree is on a portable device or network share which is not always mounted, lock it to prevent its administrative files from being pruned automatically. This also prevents it from being moved or deleted. Optionally, specify a reason for the lock with <b>--reason</b>.</p>
<p><b>move</b></p>
<p>Move a worktree to a new location. Note that the main worktree or linked worktrees containing submodules cannot be moved with this command. (The <b>git</b> <b>worktree</b> <b>repair</b> command, however, can reestablish the connection with linked worktrees if you move the main worktree manually.)</p>
<p><b>prune</b></p>
<p>Remove worktree information in <b>$GIT_DIR/worktrees</b> for worktrees whose working trees are missing. Useful after manually removing a working tree that is no longer needed (but use &quot;git worktree remove&quot; next time you want to do so). Also, if you <i>moved</i> a working tree elsewhere causing the worktree information to become dangling, see &quot;git worktree repair&quot; to reconnect the worktree to the new working tree location.</p>
<p><b>remove</b></p>
<p>Remove a worktree. Only clean worktrees (no untracked files and no modification in tracked files) can be removed. Unclean worktrees or ones with submodules can be removed with <b>--force</b>. The main worktree cannot be removed.</p>
<p><b>repair</b> [<i>&lt;path&gt;</i>...]</p>
<p>Repair worktree administrative files, if possible, if they have become corrupted or outdated due to external factors.</p><p>For instance, if the main worktree (or bare repository) is moved, linked worktrees will be unable to locate it. Running <b>repair</b> in the main worktree will reestablish the connection from linked worktrees back to the main worktree.</p>
<p>Similarly, if the working tree for a linked worktree is moved without using <b>git</b> <b>worktree</b> <b>move</b>, the main worktree (or bare repository) will be unable to locate it. Running <b>repair</b> within the recently-moved worktree will reestablish the connection. If multiple linked worktrees are moved, running <b>repair</b> from any worktree with each tree’s new <i>&lt;path&gt;</i> as an argument, will reestablish the connection to all the specified paths.</p>
<p>If both the main worktree and linked worktrees have been moved or copied manually, then running <b>repair</b> in the main worktree and specifying the new <i>&lt;path&gt;</i> of each linked worktree will reestablish all connections in both directions.</p> <p><b>unlock</b></p>
<p>Unlock a worktree, allowing it to be pruned, moved or deleted.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b></p>
<p>By default, <b>add</b> refuses to create a new worktree when <i>&lt;commit-ish&gt;</i> is a branch name and is already checked out by another worktree, or if <i>&lt;path&gt;</i> is already assigned to some worktree but is missing (for instance, if <i>&lt;path&gt;</i> was deleted manually). This option overrides these safeguards. To add a missing but locked worktree path, specify <b>--force</b> twice.</p><p><b>move</b> refuses to move a locked worktree unless <b>--force</b> is specified twice. If the destination is already assigned to some other worktree but is missing (for instance, if <i>&lt;new-path&gt;</i> was deleted manually), then <b>--force</b> allows the move to proceed; use <b>--force</b> twice if the destination is locked.</p>
<p><b>remove</b> refuses to remove an unclean worktree unless <b>--force</b> is used. To remove a locked worktree, specify <b>--force</b> twice.</p> <p><b>-b</b> <i>&lt;new-branch&gt;</i>, <b>-B</b> <i>&lt;new-branch&gt;</i></p>
<p>With <b>add</b>, create a new branch named <i>&lt;new-branch&gt;</i> starting at <i>&lt;commit-ish&gt;</i>, and check out <i>&lt;new-branch&gt;</i> into the new worktree. If <i>&lt;commit-ish&gt;</i> is omitted, it defaults to <b>HEAD</b>. By default, <b>-b</b> refuses to create a new branch if it already exists. <b>-B</b> overrides this safeguard, resetting <i>&lt;new-branch&gt;</i> to <i>&lt;commit-ish&gt;</i>.</p>
<p><b>-d</b>, <b>--detach</b></p>
<p>With <b>add</b>, detach <b>HEAD</b> in the new worktree. See &quot;DETACHED HEAD&quot; in <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1).</p>
<p><b>--checkout</b>, <b>--no-checkout</b></p>
<p>By default, <b>add</b> checks out <i>&lt;commit-ish&gt;</i>, however, <b>--no-checkout</b> can be used to suppress checkout in order to make customizations, such as configuring sparse-checkout. See &quot;Sparse checkout&quot; in <b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1).</p>
<p><b>--guess-remote</b>, <b>--no-guess-remote</b></p>
<p>With <b>worktree</b> <b>add</b> <i>&lt;path&gt;</i>, without <i>&lt;commit-ish&gt;</i>, instead of creating a new branch from <b>HEAD</b>, if there exists a tracking branch in exactly one remote matching the basename of <i>&lt;path&gt;</i>, base the new branch on the remote-tracking branch, and mark the remote-tracking branch as &quot;upstream&quot; from the new branch.</p><p>This can also be set up as the default behaviour by using the <b>worktree.guessRemote</b> config option.</p> <p><b>--relative-paths</b>, <b>--no-relative-paths</b></p>
<p>Link worktrees using relative paths or absolute paths (default). Overrides the <b>worktree.useRelativePaths</b> config option, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p><p>With <b>repair</b>, the linking files will be updated if there’s an absolute/relative mismatch, even if the links are correct.</p> <p><b>--track</b>, <b>--no-track</b></p>
<p>When creating a new branch, if <i>&lt;commit-ish&gt;</i> is a branch, mark it as &quot;upstream&quot; from the new branch. This is the default if <i>&lt;commit-ish&gt;</i> is a remote-tracking branch. See <b>--track</b> in <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details.</p>
<p><b>--lock</b></p>
<p>Keep the worktree locked after creation. This is the equivalent of <b>git</b> <b>worktree</b> <b>lock</b> after <b>git</b> <b>worktree</b> <b>add</b>, but without a race condition.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>With <b>prune</b>, do not remove anything; just report what it would remove.</p>
<p><b>--orphan</b></p>
<p>With <b>add</b>, make the new worktree and index empty, associating the worktree with a new unborn branch named <i>&lt;new-branch&gt;</i>.</p>
<p><b>--porcelain</b></p>
<p>With <b>list</b>, output in an easy-to-parse format for scripts. This format will remain stable across Git versions and regardless of user configuration. It is recommended to combine this with <b>-z</b>. See below for details.</p>
<p><b>-z</b></p>
<p>Terminate each line with a <i>NUL</i> rather than a newline when <b>--porcelain</b> is specified with <b>list</b>. This makes it possible to parse the output when a worktree path contains a newline character.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>With <b>add</b>, suppress feedback messages.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>With <b>prune</b>, report all removals.</p><p>With <b>list</b>, output additional information about worktrees (see below).</p> <p><b>--expire</b> <i>&lt;time&gt;</i></p>
<p>With <b>prune</b>, only prune missing worktrees if older than <i>&lt;time&gt;</i>.</p><p>With <b>list</b>, annotate missing worktrees as prunable if they are older than <i>&lt;time&gt;</i>.</p> <p><b>--reason</b> <i>&lt;string&gt;</i></p>
<p>With <b>lock</b> or with <b>add</b> <b>--lock</b>, an explanation why the worktree is locked.</p>
<p><i>&lt;worktree&gt;</i></p>
<p>Worktrees can be identified by path, either relative or absolute.</p><p>If the last path components in the worktree’s path is unique among worktrees, it can be used to identify a worktree. For example if you only have two worktrees, at <b>/abc/def/ghi</b> and <b>/abc/def/ggg</b>, then <b>ghi</b> or <b>def/ghi</b> is enough to point to the former worktree.</p> <h2>REFS</h2>
<p>When using multiple worktrees, some refs are shared between all worktrees, but others are specific to an individual worktree. One example is <b>HEAD</b>, which is different for each worktree. This section is about the sharing rules and how to access refs of one worktree from another.</p>
<p>In general, all pseudo refs are per-worktree and all refs starting with <b>refs/</b> are shared. Pseudo refs are ones like <b>HEAD</b> which are directly under <b>$GIT_DIR</b> instead of inside <b>$GIT_DIR/refs</b>. There are exceptions, however: refs inside <b>refs/bisect</b>, <b>refs/worktree</b> and <b>refs/rewritten</b> are not shared.</p>
<p>Refs that are per-worktree can still be accessed from another worktree via two special paths, <b>main-worktree</b> and <b>worktrees</b>. The former gives access to per-worktree refs of the main worktree, while the latter to all linked worktrees.</p>
<p>For example, <b>main-worktree/HEAD</b> or <b>main-worktree/refs/bisect/good</b> resolve to the same value as the main worktree’s <b>HEAD</b> and <b>refs/bisect/good</b> respectively. Similarly, <b>worktrees/foo/HEAD</b> or <b>worktrees/bar/refs/bisect/bad</b> are the same as <b>$GIT_COMMON_DIR/worktrees/foo/HEAD</b> and <b>$GIT_COMMON_DIR/worktrees/bar/refs/bisect/bad</b>.</p>
<p>To access refs, it’s best not to look inside <b>$GIT_DIR</b> directly. Instead use commands such as <b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1) or <b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1) which will handle refs correctly.</p> <h2>CONFIGURATION FILE</h2>
<p>By default, the repository <b>config</b> file is shared across all worktrees. If the config variables <b>core.bare</b> or <b>core.worktree</b> are present in the common config file and <b>extensions.worktreeConfig</b> is disabled, then they will be applied to the main worktree only.</p>
<p>In order to have worktree-specific configuration, you can turn on the <b>worktreeConfig</b> extension, e.g.:</p>
 <pre>$ git config extensions.worktreeConfig true</pre> 
<p>In this mode, specific configuration stays in the path pointed by <b>git</b> <b>rev-parse</b> <b>--git-path</b> <b>config.worktree</b>. You can add or update configuration in this file with <b>git</b> <b>config</b> <b>--worktree</b>. Older Git versions will refuse to access repositories with this extension.</p>
<p>Note that in this file, the exception for <b>core.bare</b> and <b>core.worktree</b> is gone. If they exist in <b>$GIT_DIR/config</b>, you must move them to the <b>config.worktree</b> of the main worktree. You may also take this opportunity to review and move other configuration that you do not want to share to all worktrees:</p>

<p>•<b>core.worktree</b> should never be shared.</p>

<p>•<b>core.bare</b> should not be shared if the value is <b>core.bare=true</b>.</p>

<p>•<b>core.sparseCheckout</b> should not be shared, unless you are sure you always use sparse checkout for all worktrees.</p>
<p>See the documentation of <b>extensions.worktreeConfig</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details.</p> <h2>DETAILS</h2>
<p>Each linked worktree has a private sub-directory in the repository’s <b>$GIT_DIR/worktrees</b> directory. The private sub-directory’s name is usually the base name of the linked worktree’s path, possibly appended with a number to make it unique. For example, when <b>$GIT_DIR=/path/main/.git</b> the command <b>git</b> <b>worktree</b> <b>add</b> <b>/path/other/test-next</b> <b>next</b> creates the linked worktree in <b>/path/other/test-next</b> and also creates a <b>$GIT_DIR/worktrees/test-next</b> directory (or <b>$GIT_DIR/worktrees/test-next1</b> if <b>test-next</b> is already taken).</p>
<p>Within a linked worktree, <b>$GIT_DIR</b> is set to point to this private directory (e.g. <b>/path/main/.git/worktrees/test-next</b> in the example) and <b>$GIT_COMMON_DIR</b> is set to point back to the main worktree’s <b>$GIT_DIR</b> (e.g. <b>/path/main/.git</b>). These settings are made in a <b>.git</b> file located at the top directory of the linked worktree.</p>
<p>Path resolution via <b>git</b> <b>rev-parse</b> <b>--git-path</b> uses either <b>$GIT_DIR</b> or <b>$GIT_COMMON_DIR</b> depending on the path. For example, in the linked worktree <b>git</b> <b>rev-parse</b> <b>--git-path</b> <b>HEAD</b> returns <b>/path/main/.git/worktrees/test-next/HEAD</b> (not <b>/path/other/test-next/.git/HEAD</b> or <b>/path/main/.git/HEAD</b>) while <b>git</b> <b>rev-parse</b> <b>--git-path</b> <b>refs/heads/master</b> uses <b>$GIT_COMMON_DIR</b> and returns <b>/path/main/.git/refs/heads/master</b>, since refs are shared across all worktrees, except <b>refs/bisect</b>, <b>refs/worktree</b> and <b>refs/rewritten</b>.</p>
<p>See <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) for more information. The rule of thumb is do not make any assumption about whether a path belongs to <b>$GIT_DIR</b> or <b>$GIT_COMMON_DIR</b> when you need to directly access something inside <b>$GIT_DIR</b>. Use <b>git</b> <b>rev-parse</b> <b>--git-path</b> to get the final path.</p>
<p>If you manually move a linked worktree, you need to update the <b>gitdir</b> file in the entry’s directory. For example, if a linked worktree is moved to <b>/newpath/test-next</b> and its <b>.git</b> file points to <b>/path/main/.git/worktrees/test-next</b>, then update <b>/path/main/.git/worktrees/test-next/gitdir</b> to reference <b>/newpath/test-next</b> instead. Better yet, run <b>git</b> <b>worktree</b> <b>repair</b> to reestablish the connection automatically.</p>
<p>To prevent a <b>$GIT_DIR/worktrees</b> entry from being pruned (which can be useful in some situations, such as when the entry’s worktree is stored on a portable device), use the <b>git</b> <b>worktree</b> <b>lock</b> command, which adds a file named <b>locked</b> to the entry’s directory. The file contains the reason in plain text. For example, if a linked worktree’s <b>.git</b> file points to <b>/path/main/.git/worktrees/test-next</b> then a file named <b>/path/main/.git/worktrees/test-next/locked</b> will prevent the <b>test-next</b> entry from being pruned. See <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) for details.</p>
<p>When <b>extensions.worktreeConfig</b> is enabled, the config file <b>.git/worktrees/</b><i>&lt;id&gt;</i><b>/config.worktree</b> is read after <b>.git/config</b> is.</p> <h2>LIST OUTPUT FORMAT</h2>
<p>The <b>worktree</b> <b>list</b> command has two output formats. The default format shows the details on a single line with columns. For example:</p>
 <pre>$ git worktree list
/path/to/bare-source            (bare)
/path/to/linked-worktree        abcd1234 [master]
/path/to/other-linked-worktree  1234abc  (detached HEAD)</pre> 
<p>The command also shows annotations for each worktree, according to its state. These annotations are:</p>

<p>•<b>locked</b>, if the worktree is locked.</p>

<p>•<b>prunable</b>, if the worktree can be pruned via <b>git</b> <b>worktree</b> <b>prune</b>.</p>
 <pre>$ git worktree list
/path/to/linked-worktree    abcd1234 [master]
/path/to/locked-worktree    acbd5678 (brancha) locked
/path/to/prunable-worktree  5678abc  (detached HEAD) prunable</pre> 
<p>For these annotations, a reason might also be available and this can be seen using the verbose mode. The annotation is then moved to the next line indented followed by the additional information.</p>
 <pre>$ git worktree list --verbose
/path/to/linked-worktree              abcd1234 [master]
/path/to/locked-worktree-no-reason    abcd5678 (detached HEAD) locked
/path/to/locked-worktree-with-reason  1234abcd (brancha)
        locked: worktree path is mounted on a portable device
/path/to/prunable-worktree            5678abc1 (detached HEAD)
        prunable: gitdir file points to non-existent location</pre> 
<p>Note that the annotation is moved to the next line if the additional information is available, otherwise it stays on the same line as the worktree itself.</p> <h3>Porcelain Format</h3>
<p>The porcelain format has a line per attribute. If <b>-z</b> is given then the lines are terminated with NUL rather than a newline. Attributes are listed with a label and value separated by a single space. Boolean attributes (like <b>bare</b> and <b>detached</b>) are listed as a label only, and are present only if the value is true. Some attributes (like <b>locked</b>) can be listed as a label only or with a value depending upon whether a reason is available. The first attribute of a worktree is always <b>worktree</b>, an empty line indicates the end of the record. For example:</p>
 <pre>$ git worktree list --porcelain
worktree /path/to/bare-source
bare
worktree /path/to/linked-worktree
HEAD abcd1234abcd1234abcd1234abcd1234abcd1234
branch refs/heads/master
worktree /path/to/other-linked-worktree
HEAD 1234abc1234abc1234abc1234abc1234abc1234a
detached
worktree /path/to/linked-worktree-locked-no-reason
HEAD 5678abc5678abc5678abc5678abc5678abc5678c
branch refs/heads/locked-no-reason
locked
worktree /path/to/linked-worktree-locked-with-reason
HEAD 3456def3456def3456def3456def3456def3456b
branch refs/heads/locked-with-reason
locked reason why is locked
worktree /path/to/linked-worktree-prunable
HEAD 1233def1234def1234def1234def1234def1234b
detached
prunable gitdir file points to non-existent location</pre> 
<p>Unless <b>-z</b> is used any &quot;unusual&quot; characters in the lock reason such as newlines are escaped and the entire reason is quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). For Example:</p>
 <pre>$ git worktree list --porcelain
...
locked &quot;reason\nwhy is locked&quot;
...</pre>  <h2>EXAMPLES</h2>
<p>You are in the middle of a refactoring session and your boss comes in and demands that you fix something immediately. You might typically use <b><a href="/docs/linux/man/1-git-stash/">git-stash</a></b>(1) to store your changes away temporarily, however, your working tree is in such a state of disarray (with new, moved, and removed files, and other bits and pieces strewn around) that you don’t want to risk disturbing any of it. Instead, you create a temporary linked worktree to make the emergency fix, remove it when done, and then resume your earlier refactoring session.</p>
 <pre>$ git worktree add -b emergency-fix ../temp master
$ pushd ../temp
# ... hack hack hack ...
$ git commit -a -m 'emergency fix for boss'
$ popd
$ git worktree remove ../temp</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>worktree.guessRemote</b></p>
<p>If no branch is specified and neither <b>-b</b> nor <b>-B</b> nor <b>--detach</b> is used, then <b>git</b> <b>worktree</b> <b>add</b> defaults to creating a new branch from HEAD. If <b>worktree.guessRemote</b> is set to true, <b>worktree</b> <b>add</b> tries to find a remote-tracking branch whose name uniquely matches the new branch name. If such a branch exists, it is checked out and set as &quot;upstream&quot; for the new branch. If no such match can be found, it falls back to creating a new branch from the current <b>HEAD</b>.</p>
<p><b>worktree.useRelativePaths</b></p>
<p>Link worktrees using relative paths (when &quot;<b>true</b>&quot;) or absolute paths (when &quot;<b>false</b>&quot;). This is particularly useful for setups where the repository and worktrees may be moved between different locations or environments. Defaults to &quot;<b>false</b>&quot;.</p><p>Note that setting <b>worktree.useRelativePaths</b> to &quot;<b>true</b>&quot; implies enabling the <b>extensions.relativeWorktrees</b> config (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), thus making it incompatible with older versions of Git.</p> <h2>BUGS</h2>
<p>Multiple checkout in general is still experimental, and the support for submodules is incomplete. It is NOT recommended to make multiple checkouts of a superproject.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
