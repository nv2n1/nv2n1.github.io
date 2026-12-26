---

title: "git-switch(1)"
name: "git-switch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-switch/"
description: "git-switch – Switch branches"
---

<p>git-switch – Switch branches</p> <h2>SYNOPSIS</h2>
<pre><code>git switch [&lt;options&gt;] [--no-guess] &lt;branch&gt;
git switch [&lt;options&gt;] --detach [&lt;start-point&gt;]
git switch [&lt;options&gt;] (-c|-C) &lt;new-branch&gt; [&lt;start-point&gt;]
git switch [&lt;options&gt;] --orphan &lt;new-branch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Switch to a specified branch. The working tree and the index are updated to match the branch. All new commits will be added to the tip of this branch.</p>
<p>Optionally a new branch could be created with either <b>-c</b>, <b>-C</b>, automatically from a remote branch of same name (see <b>--guess</b>), or detach the working tree from any branch with <b>--detach</b>, along with switching.</p>
<p>Switching branches does not require a clean index and working tree (i.e. no differences compared to <b>HEAD</b>). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with <b>--discard-changes</b> or <b>--merge</b>.</p> <h2>OPTIONS</h2>
<p><i>&lt;branch&gt;</i></p>
<p>Branch to switch to.</p>
<p><i>&lt;new-branch&gt;</i></p>
<p>Name for the new branch.</p>
<p><i>&lt;start-point&gt;</i></p>
<p>The starting point for the new branch. Specifying a <i>&lt;start-point&gt;</i> allows you to create a branch based on some other point in history than where <b>HEAD</b> currently points. (Or, in the case of <b>--detach</b>, allows you to inspect and detach from some other point.)</p><p>You can use the <b>@</b>{-<i>&lt;N&gt;</i>} syntax to refer to the <i>&lt;N&gt;</i>-th last branch/commit switched to using <b>git</b> <b>switch</b> or <b>git</b> <b>checkout</b> operation. You may also specify <b>-</b> which is synonymous to <b>@</b>{-1}. This is often used to switch quickly between two branches, or to undo a branch switch by mistake.</p>
<p>As a special case, you may use <i>&lt;rev-a&gt;</i><b>...</b><i>&lt;rev-b&gt;</i> as a shortcut for the merge base of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i> if there is exactly one merge base. You can leave out at most one of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i>, in which case it defaults to <b>HEAD</b>.</p> <p><b>-c</b> <i>&lt;new-branch&gt;</i>, <b>--create</b> <i>&lt;new-branch&gt;</i></p>
<p>Create a new branch named <i>&lt;new-branch&gt;</i> starting at <i>&lt;start-point&gt;</i> before switching to the branch. This is the transactional equivalent of</p> <pre>$ git branch &lt;new-branch&gt;
$ git switch &lt;new-branch&gt;</pre> <p>that is to say, the branch is not reset/created unless <b>git</b> <b>switch</b> is successful (e.g., when the branch is in use in another worktree, not just the current branch stays the same, but the branch is not reset to the start-point, either).</p> <p><b>-C</b> <i>&lt;new-branch&gt;</i>, <b>--force-create</b> <i>&lt;new-branch&gt;</i></p>
<p>Similar to <b>--create</b> except that if <i>&lt;new-branch&gt;</i> already exists, it will be reset to <i>&lt;start-point&gt;</i>. This is a convenient shortcut for:</p> <pre>$ git branch -f _&lt;new-branch&gt;_
$ git switch _&lt;new-branch&gt;_</pre>  <p><b>-d</b>, <b>--detach</b></p>
<p>Switch to a commit for inspection and discardable experiments. See the &quot;DETACHED HEAD&quot; section in <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1) for details.</p>
<p><b>--guess</b>, <b>--no-guess</b></p>
<p>If <i>&lt;branch&gt;</i> is not found but there does exist a tracking branch in exactly one remote (call it <i>&lt;remote&gt;</i>) with a matching name, treat as equivalent to</p> <pre>$ git switch -c &lt;branch&gt; --track &lt;remote&gt;/&lt;branch&gt;</pre> <p>If the branch exists in multiple remotes and one of them is named by the <b>checkout.defaultRemote</b> configuration variable, we’ll use that one for the purposes of disambiguation, even if the <i>&lt;branch&gt;</i> isn’t unique across all remotes. Set it to e.g. <b>checkout.defaultRemote=origin</b> to always checkout remote branches from there if <i>&lt;branch&gt;</i> is ambiguous but exists on the <i>origin</i> remote. See also <b>checkout.defaultRemote</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--guess</b> is the default behavior. Use <b>--no-guess</b> to disable it.</p>
<p>The default behavior can be set via the <b>checkout.guess</b> configuration variable.</p> <p><b>-f</b>, <b>--force</b></p>
<p>An alias for <b>--discard-changes</b>.</p>
<p><b>--discard-changes</b></p>
<p>Proceed even if the index or the working tree differs from <b>HEAD</b>. Both the index and working tree are restored to match the switching target. If <b>--recurse-submodules</b> is specified, submodule content is also restored to match the switching target. This is used to throw away local changes.</p>
<p><b>-m</b>, <b>--merge</b></p>
<p>If you have local modifications to one or more files that are different between the current branch and the branch to which you are switching, the command normally refuses to switch branches in order to preserve your modifications in context. However, with this option, the conflicting local changes are automatically stashed before the switch and reapplied afterwards. If the local changes do not overlap with the differences between branches, the switch proceeds without stashing. If reapplying the stash results in conflicts, the entry is saved to the stash list. Resolve the conflicts and run <b>git</b> <b>stash</b> <b>drop</b> when done, or clear the working tree (e.g. with <b>git</b> <b>reset</b> <b>--hard</b>) before running <b>git</b> <b>stash</b> <b>pop</b> later to re-apply your changes.</p>
<p><b>--conflict=</b><i>&lt;style&gt;</i></p>
<p>The same as <b>--merge</b> option above, but changes the way the conflicting hunks are presented, overriding the <b>merge.conflictStyle</b> configuration variable. Possible values are <b>merge</b> (default), <b>diff3</b>, and <b>zdiff3</b>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet, suppress feedback messages.</p>
<p><b>--progress</b>, <b>--no-progress</b></p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless <b>--quiet</b> is specified. This flag enables progress reporting even if not attached to a terminal, regardless of <b>--quiet</b>.</p>
<p><b>-t</b>, <b>--track</b>[ (<b>direct</b>|<b>inherit</b>)]</p>
<p>When creating a new branch, set up &quot;upstream&quot; configuration. <b>-c</b> is implied. See <b>--track</b> in <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details.</p><p>If no <b>-c</b> option is given, the name of the new branch will be derived from the remote-tracking branch, by looking at the local part of the refspec configured for the corresponding remote, and then stripping the initial part up to the &quot;*&quot;. This would tell us to use <b>hack</b> as the local branch when branching off of <b>origin/hack</b> (or <b>remotes/origin/hack</b>, or even <b>refs/remotes/origin/hack</b>). If the given name has no slash, or the above guessing results in an empty name, the guessing is aborted. You can explicitly give a name with <b>-c</b> in such a case.</p> <p><b>--no-track</b></p>
<p>Do not set up &quot;upstream&quot; configuration, even if the <b>branch.autoSetupMerge</b> configuration variable is true.</p>
<p><b>--orphan</b> <i>&lt;new-branch&gt;</i></p>
<p>Create a new unborn branch, named <i>&lt;new-branch&gt;</i>. All tracked files are removed.</p>
<p><b>--ignore-other-worktrees</b></p>
<p><b>git</b> <b>switch</b> refuses when the wanted ref is already checked out by another worktree. This option makes it check the ref out anyway. In other words, the ref can be held by more than one worktree.</p>
<p><b>--recurse-submodules</b>, <b>--no-recurse-submodules</b></p>
<p>Using <b>--recurse-submodules</b> will update the content of all active submodules according to the commit recorded in the superproject. If nothing (or <b>--no-recurse-submodules</b>) is used, submodules working trees will not be updated. Just like <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1), this will detach <b>HEAD</b> of the submodules.</p> <h2>EXAMPLES</h2>
<p>The following command switches to the &quot;master&quot; branch:</p>
 <pre>$ git switch master</pre> 
<p>After working in the wrong branch, switching to the correct branch would be done using:</p>
 <pre>$ git switch mytopic</pre> 
<p>However, your &quot;wrong&quot; branch and correct &quot;mytopic&quot; branch may differ in files that you have modified locally, in which case the above switch would fail like this:</p>
 <pre>$ git switch mytopic
error: You have local changes to 'frotz'; not switching branches.</pre> 
<p>You can give the <b>-m</b> flag to the command, which will carry your local changes to the new branch:</p>
 <pre>$ git switch -m mytopic
Applied autostash.
Switched to branch 'mytopic'
The following paths have local changes:
M       frotz</pre> 
<p>After the switch, the local modifications are reapplied and are <i>not</i> registered in your index file, so <b>git</b> <b>diff</b> would show you what changes you made since the tip of the new branch.</p>
<p>To switch back to the previous branch before we switched to mytopic (i.e. &quot;master&quot; branch):</p>
 <pre>$ git switch -</pre> 
<p>You can grow a new branch from any commit. For example, switch to &quot;<b>HEAD~3</b>&quot; and create branch &quot;<b>fixup</b>&quot;:</p>
 <pre>$ git switch -c fixup HEAD~3
Switched to a new branch 'fixup'</pre> 
<p>If you want to start a new branch from a remote branch of the same name:</p>
 <pre>$ git switch new-topic
Branch `new-topic` set up to track remote branch `new-topic` from `origin`
Switched to a new branch `new-topic`</pre> 
<p>To check out commit <b>HEAD~3</b> for temporary inspection or experiment without creating a new branch:</p>
 <pre>$ git switch --detach HEAD~3
HEAD is now at 9fc9555312 Merge branch 'cc/shared-index-permbits'</pre> 
<p>If it turns out whatever you have done is worth keeping, you can always create a new name for it (without switching away):</p>
 <pre>$ git switch -c good-surprises</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>checkout.defaultRemote</b></p>
<p>When you run <b>git</b> <b>checkout</b> <i>&lt;something&gt;</i> or <b>git</b> <b>switch</b> <i>&lt;something&gt;</i> and only have one remote, it may implicitly fall back on checking out and tracking e.g. <b>origin/</b><i>&lt;something&gt;</i>. This stops working as soon as you have more than one remote with a <i>&lt;something&gt;</i> reference. This setting allows for setting the name of a preferred remote that should always win when it comes to disambiguation. The typical use-case is to set this to <b>origin</b>.</p><p>Currently this is used by <b><a href="/docs/linux/man/1-git-switch/">git-switch</a></b>(1) and <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1) when <b>git</b> <b>checkout</b> <i>&lt;something&gt;</i> or <b>git</b> <b>switch</b> <i>&lt;something&gt;</i> will checkout the <i>&lt;something&gt;</i> branch on another remote, and by <b><a href="/docs/linux/man/1-git-worktree/">git-worktree</a></b>(1) when <b>git</b> <b>worktree</b> <b>add</b> refers to a remote branch. This setting might be used for other checkout-like commands or functionality in the future.</p> <p><b>checkout.guess</b></p>
<p>Provides the default value for the <b>--guess</b> or <b>--no-guess</b> option in <b>git</b> <b>checkout</b> and <b>git</b> <b>switch</b>. See <b><a href="/docs/linux/man/1-git-switch/">git-switch</a></b>(1) and <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1).</p>
<p><b>checkout.workers</b></p>
<p>The number of parallel workers to use when updating the working tree. The default is one, i.e. sequential execution. If set to a value less than one, Git will use as many workers as the number of logical cores available. This setting and <b>checkout.thresholdForParallelism</b> affect all commands that perform checkout. E.g. checkout, clone, reset, sparse-checkout, etc.</p>
<p><br/>
<b>Note</b>
<br/>
Parallel checkout usually delivers better performance for repositories located on SSDs or over NFS. For repositories on spinning disks and/or machines with a small number of cores, the default sequential checkout often performs better. The size and compression level of a repository might also influence how well the parallel version performs.</p> <p><b>checkout.thresholdForParallelism</b></p>
<p>When running parallel checkout with a small number of files, the cost of subprocess spawning and inter-process communication might outweigh the parallelization gains. This setting allows you to define the minimum number of files for which parallel checkout should be attempted. The default is 100.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1), <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
