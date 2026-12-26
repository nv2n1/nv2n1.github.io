---

title: "git-checkout(1)"
name: "git-checkout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-checkout/"
description: "git-checkout – Switch branches or restore working tree files"
---

<p>git-checkout – Switch branches or restore working tree files</p> <h2>SYNOPSIS</h2>
<pre><code>git checkout [-q] [-f] [-m] [&lt;branch&gt;]
git checkout [-q] [-f] [-m] --detach [&lt;branch&gt;]
git checkout [-q] [-f] [-m] [--detach] &lt;commit&gt;
git checkout [-q] [-f] [-m] [[-b|-B|--orphan] &lt;new-branch&gt;] [&lt;start-point&gt;]
git checkout &lt;tree-ish&gt; [--] &lt;pathspec&gt;...
git checkout &lt;tree-ish&gt; --pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]
git checkout [-f|--ours|--theirs|-m|--conflict=&lt;style&gt;] [--] &lt;pathspec&gt;...
git checkout [-f|--ours|--theirs|-m|--conflict=&lt;style&gt;] --pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]
git checkout (-p|--patch) [&lt;tree-ish&gt;] [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>git</b> <b>checkout</b> has two main modes:</p>

<p>1.<b>Switch branches</b>, with <b>git</b> <b>checkout</b> <i>&lt;branch&gt;</i></p>

<p>2.<b>Restore a different version of a file</b>, for example with <b>git</b> <b>checkout</b> <i>&lt;commit&gt;</i> <i>&lt;filename&gt;</i> or <b>git</b> <b>checkout</b> <i>&lt;filename&gt;</i></p>
<p>See ARGUMENT DISAMBIGUATION below for how Git decides which one to do.</p>
<p><b>git</b> <b>checkout</b> [<i>&lt;branch&gt;</i>]</p>
<p>Switch to <i>&lt;branch&gt;</i>. This sets the current branch to <i>&lt;branch&gt;</i> and updates the files in your working directory. The checkout will fail if there are uncommitted changes to any files where <i>&lt;branch&gt;</i> and your current commit have different content. Uncommitted changes will otherwise be kept.</p><p>If <i>&lt;branch&gt;</i> is not found but there does exist a tracking branch in exactly one remote (call it <i>&lt;remote&gt;</i>) with a matching name and <b>--no-guess</b> is not specified, treat as equivalent to</p>
 <pre>$ git checkout -b &lt;branch&gt; --track &lt;remote&gt;/&lt;branch&gt;</pre> <p>Running <b>git</b> <b>checkout</b> without specifying a branch has no effect except to print out the tracking information for the current branch.</p> <p><b>git</b> <b>checkout</b> <b>-b</b> <i>&lt;new-branch&gt;</i> [<i>&lt;start-point&gt;</i>]</p>
<p>Create a new branch named <i>&lt;new-branch&gt;</i>, start it at <i>&lt;start-point&gt;</i> (defaults to the current commit), and check out the new branch. You can use the <b>--track</b> or <b>--no-track</b> options to set the branch’s upstream tracking information.</p><p>This will fail if there’s an error checking out <i>&lt;new-branch&gt;</i>, for example if checking out the <i>&lt;start-point&gt;</i> commit would overwrite your uncommitted changes.</p> <p><b>git</b> <b>checkout</b> <b>-B</b> <i>&lt;branch&gt;</i> [<i>&lt;start-point&gt;</i>]</p>
<p>The same as <b>-b</b>, except that if the branch already exists it resets <i>&lt;branch&gt;</i> to the start point instead of failing.</p>
<p><b>git</b> <b>checkout</b> <b>--detach</b> [<i>&lt;branch&gt;</i>], <b>git</b> <b>checkout</b> [<b>--detach</b>] <i>&lt;commit&gt;</i></p>
<p>The same as <b>git</b> <b>checkout</b> <i>&lt;branch&gt;</i>, except that instead of pointing <b>HEAD</b> at the branch, it points <b>HEAD</b> at the commit ID. See the &quot;DETACHED HEAD&quot; section below for more.</p><p>Omitting <i>&lt;branch&gt;</i> detaches <b>HEAD</b> at the tip of the current branch.</p> <p><b>git</b> <b>checkout</b> <i>&lt;tree-ish&gt;</i> [<b>--</b>] <i>&lt;pathspec&gt;</i>..., <b>git</b> <b>checkout</b> <i>&lt;tree-ish&gt;</i> <b>--pathspec-from-file=</b><i>&lt;file&gt;</i> [<b>--pathspec-file-nul</b>]</p>
<p>Replace the specified files and/or directories with the version from the given commit or tree and add them to the index (also known as &quot;staging area&quot;).</p><p>For example, <b>git</b> <b>checkout</b> <b>main</b> <b>file.txt</b> will replace <b>file.txt</b> with the version from <b>main</b>.</p> <p><b>git</b> <b>checkout</b> [<b>-f</b>|<b>--ours</b>|<b>--theirs</b>|<b>-m</b>|<b>--conflict=</b><i>&lt;style&gt;</i>] [<b>--</b>] <i>&lt;pathspec&gt;</i>..., <b>git</b> <b>checkout</b> [<b>-f</b>|<b>--ours</b>|<b>--theirs</b>|<b>-m</b>|<b>--conflict=</b><i>&lt;style&gt;</i>] <b>--pathspec-from-file=</b><i>&lt;file&gt;</i> [<b>--pathspec-file-nul</b>]</p>
<p>Replace the specified files and/or directories with the version from the index.</p><p>For example, if you check out a commit, edit <b>file.txt</b>, and then decide those changes were a mistake, <b>git</b> <b>checkout</b> <b>file.txt</b> will discard any unstaged changes to <b>file.txt</b>.</p>
<p>This will fail if the file has a merge conflict and you haven’t yet run <b>git</b> <b>add</b> <b>file.txt</b> (or something equivalent) to mark it as resolved. You can use <b>-f</b> to ignore the unmerged files instead of failing, use <b>--ours</b> or <b>--theirs</b> to replace them with the version from a specific side of the merge, or use <b>-m</b> to replace them with the original conflicted merge result.</p> <p><b>git</b> <b>checkout</b> (<b>-p</b>|<b>--patch</b>) [<i>&lt;tree-ish&gt;</i>] [<b>--</b>] [<i>&lt;pathspec&gt;</i>...]</p>
<p>This is similar to the previous two modes, but lets you use the interactive interface to show the &quot;diff&quot; output and choose which hunks to use in the result. See below for the description of <b>--patch</b> option.</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet, suppress feedback messages.</p>
<p><b>--progress</b>, <b>--no-progress</b></p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless <b>--quiet</b> is specified. This flag enables progress reporting even if not attached to a terminal, regardless of <b>--quiet</b>.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>When switching branches, proceed even if the index or the working tree differs from <b>HEAD</b>, and even if there are untracked files in the way. This is used to throw away local changes and any untracked files or directories that are in the way.</p><p>When checking out paths from the index, do not fail upon unmerged entries; instead, unmerged entries are ignored.</p> <p><b>--ours</b>, <b>--theirs</b></p>
<p>When checking out paths from the index, check out stage #2 (<b>ours</b>) or #3 (<b>theirs</b>) for unmerged paths.</p><p>Note that during <b>git</b> <b>rebase</b> and <b>git</b> <b>pull</b> <b>--rebase</b>, <b>ours</b> and <b>theirs</b> may appear swapped; <b>--ours</b> gives the version from the branch the changes are rebased onto, while <b>--theirs</b> gives the version from the branch that holds your work that is being rebased.</p>
<p>This is because <b>rebase</b> is used in a workflow that treats the history at the remote as the shared canonical one, and treats the work done on the branch you are rebasing as the third-party work to be integrated, and you are temporarily assuming the role of the keeper of the canonical history during the rebase. As the keeper of the canonical history, you need to view the history from the remote as <b>ours</b> (i.e. &quot;our shared canonical history&quot;), while what you did on your side branch as <b>theirs</b> (i.e. &quot;one contributor’s work on top of it&quot;).</p> <p><b>-b</b> <i>&lt;new-branch&gt;</i></p>
<p>Create a new branch named <i>&lt;new-branch&gt;</i>, start it at <i>&lt;start-point&gt;</i>, and check the resulting branch out; see <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details.</p>
<p><b>-B</b> <i>&lt;new-branch&gt;</i></p>
<p>The same as <b>-b</b>, except that if the branch already exists it resets <i>&lt;branch&gt;</i> to the start point instead of failing.</p>
<p><b>-t</b>, <b>--track</b>[<b>=</b>(<b>direct</b>|<b>inherit</b>)]</p>
<p>When creating a new branch, set up &quot;upstream&quot; configuration. See <b>--track</b> in <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details. As a convenience, --track without -b implies branch creation.</p><p>If no <b>-b</b> option is given, the name of the new branch will be derived from the remote-tracking branch, by looking at the local part of the refspec configured for the corresponding remote, and then stripping the initial part up to the &quot;*&quot;. This would tell us to use <b>hack</b> as the local branch when branching off of <b>origin/hack</b> (or <b>remotes/origin/hack</b>, or even <b>refs/remotes/origin/hack</b>). If the given name has no slash, or the above guessing results in an empty name, the guessing is aborted. You can explicitly give a name with <b>-b</b> in such a case.</p> <p><b>--no-track</b></p>
<p>Do not set up &quot;upstream&quot; configuration, even if the <b>branch.autoSetupMerge</b> configuration variable is true.</p>
<p><b>--guess</b>, <b>--no-guess</b></p>
<p>If <i>&lt;branch&gt;</i> is not found but there does exist a tracking branch in exactly one remote (call it <i>&lt;remote&gt;</i>) with a matching name, treat as equivalent to</p> <pre>$ git checkout -b &lt;branch&gt; --track &lt;remote&gt;/&lt;branch&gt;</pre> <p>If the branch exists in multiple remotes and one of them is named by the <b>checkout.defaultRemote</b> configuration variable, we’ll use that one for the purposes of disambiguation, even if the <i>&lt;branch&gt;</i> isn’t unique across all remotes. Set it to e.g. <b>checkout.defaultRemote=origin</b> to always checkout remote branches from there if <i>&lt;branch&gt;</i> is ambiguous but exists on the <i>origin</i> remote. See also <b>checkout.defaultRemote</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--guess</b> is the default behavior. Use <b>--no-guess</b> to disable it.</p>
<p>The default behavior can be set via the <b>checkout.guess</b> configuration variable.</p> <p><b>-l</b></p>
<p>Create the new branch’s reflog; see <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details.</p>
<p><b>-d</b>, <b>--detach</b></p>
<p>Rather than checking out a branch to work on it, check out a commit for inspection and discardable experiments. This is the default behavior of <b>git</b> <b>checkout</b> <i>&lt;commit&gt;</i> when <i>&lt;commit&gt;</i> is not a branch name. See the &quot;DETACHED HEAD&quot; section below for details.</p>
<p><b>--orphan</b> <i>&lt;new-branch&gt;</i></p>
<p>Create a new unborn branch, named <i>&lt;new-branch&gt;</i>, started from <i>&lt;start-point&gt;</i> and switch to it. The first commit made on this new branch will have no parents and it will be the root of a new history totally disconnected from all the other branches and commits.</p><p>The index and the working tree are adjusted as if you had previously run <b>git</b> <b>checkout</b> <i>&lt;start-point&gt;</i>. This allows you to start a new history that records a set of paths similar to <i>&lt;start-point&gt;</i> by easily running <b>git</b> <b>commit</b> <b>-a</b> to make the root commit.</p>
<p>This can be useful when you want to publish the tree from a commit without exposing its full history. You might want to do this to publish an open source branch of a project whose current tree is &quot;clean&quot;, but whose full history contains proprietary or otherwise encumbered bits of code.</p>
<p>If you want to start a disconnected history that records a set of paths that is totally different from the one of <i>&lt;start-point&gt;</i>, then you should clear the index and the working tree right after creating the orphan branch by running <b>git</b> <b>rm</b> <b>-rf</b> . from the top level of the working tree. Afterwards you will be ready to prepare your new files, repopulating the working tree, by copying them from elsewhere, extracting a tarball, etc.</p> <p><b>--ignore-skip-worktree-bits</b></p>
<p>In sparse checkout mode, <b>git</b> <b>checkout</b> <b>--</b> <i>&lt;path&gt;</i>... would update only entries matched by <i>&lt;paths&gt;</i> and sparse patterns in <b>$GIT_DIR/info/sparse-checkout</b>. This option ignores the sparse patterns and adds back any files in <i>&lt;path&gt;</i>....</p>
<p><b>-m</b>, <b>--merge</b></p>
<p>When switching branches, if you have local modifications to one or more files that are different between the current branch and the branch to which you are switching, the command refuses to switch branches in order to preserve your modifications in context. With this option, the conflicting local changes are automatically stashed before the switch and reapplied afterwards. If the local changes do not overlap with the differences between branches, the switch proceeds without stashing. If reapplying the stash results in conflicts, the entry is saved to the stash list. Resolve the conflicts and run <b>git</b> <b>stash</b> <b>drop</b> when done, or clear the working tree (e.g. with <b>git</b> <b>reset</b> <b>--hard</b>) before running <b>git</b> <b>stash</b> <b>pop</b> later to re-apply your changes.</p><p>When checking out paths from the index, this option lets you recreate the conflicted merge in the specified paths. This option cannot be used when checking out paths from a tree-ish.</p> <p><b>--conflict=</b><i>&lt;style&gt;</i></p>
<p>The same as <b>--merge</b> option above, but changes the way the conflicting hunks are presented, overriding the <b>merge.conflictStyle</b> configuration variable. Possible values are <b>merge</b> (default), <b>diff3</b>, and <b>zdiff3</b>.</p>
<p><b>-p</b>, <b>--patch</b></p>
<p>Interactively select hunks in the difference between the <i>&lt;tree-ish&gt;</i> (or the index, if unspecified) and the working tree. The chosen hunks are then applied in reverse to the working tree (and if a <i>&lt;tree-ish&gt;</i> was specified, the index).</p><p>This means that you can use <b>git</b> <b>checkout</b> <b>-p</b> to selectively discard edits from your current working tree. See the &quot;Interactive Mode&quot; section of <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) to learn how to operate the <b>--patch</b> mode.</p>
<p>Note that this option uses the no overlay mode by default (see also <b>--overlay</b>), and currently doesn’t support overlay mode.</p> <p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident).</p>
<p><b>--inter-hunk-context=</b><i>&lt;n&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>--ignore-other-worktrees</b></p>
<p><b>git</b> <b>checkout</b> refuses when the wanted branch is already checked out or otherwise in use by another worktree. This option makes it check the branch out anyway. In other words, the branch can be in use by more than one worktree.</p>
<p><b>--overwrite-ignore</b>, <b>--no-overwrite-ignore</b></p>
<p>Silently overwrite ignored files when switching branches. This is the default behavior. Use <b>--no-overwrite-ignore</b> to abort the operation when the new branch contains ignored files.</p>
<p><b>--recurse-submodules</b>, <b>--no-recurse-submodules</b></p>
<p>Using <b>--recurse-submodules</b> will update the content of all active submodules according to the commit recorded in the superproject. If local modifications in a submodule would be overwritten the checkout will fail unless <b>-f</b> is used. If nothing (or <b>--no-recurse-submodules</b>) is used, submodules working trees will not be updated. Just like <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1), this will detach <b>HEAD</b> of the submodule.</p>
<p><b>--overlay</b>, <b>--no-overlay</b></p>
<p>In the default overlay mode, <b>git</b> <b>checkout</b> never removes files from the index or the working tree. When specifying <b>--no-overlay</b>, files that appear in the index and working tree, but not in <i>&lt;tree-ish&gt;</i> are removed, to make them match <i>&lt;tree-ish&gt;</i> exactly.</p>
<p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>Pathspec is passed in <i>&lt;file&gt;</i> instead of commandline args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by <i>LF</i> or <i>CR</i>/<i>LF</i>. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p>
<p><b>--pathspec-file-nul</b></p>
<p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with <i>NUL</i> character and all other characters are taken literally (including newlines and quotes).</p>
<p><i>&lt;branch&gt;</i></p>
<p>Branch to checkout; if it refers to a branch (i.e., a name that, when prepended with &quot;refs/heads/&quot;, is a valid ref), then that branch is checked out. Otherwise, if it refers to a valid commit, your <b>HEAD</b> becomes &quot;detached&quot; and you are no longer on any branch (see below for details).</p><p>You can use the <b>@</b>{-N} syntax to refer to the N-th last branch/commit checked out using &quot;git checkout&quot; operation. You may also specify <b>-</b> which is synonymous to <b>@</b>{-1}.</p>
<p>As a special case, you may use <i>&lt;rev-a&gt;</i><b>...</b><i>&lt;rev-b&gt;</i> as a shortcut for the merge base of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i> if there is exactly one merge base. You can leave out at most one of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i>, in which case it defaults to <b>HEAD</b>.</p> <p><i>&lt;new-branch&gt;</i></p>
<p>Name for the new branch.</p>
<p><i>&lt;start-point&gt;</i></p>
<p>The name of a commit at which to start the new branch; see <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) for details. Defaults to <b>HEAD</b>.</p><p>As a special case, you may use <i>&lt;rev-a&gt;</i><b>...</b><i>&lt;rev-b&gt;</i> as a shortcut for the merge base of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i> if there is exactly one merge base. You can leave out at most one of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i>, in which case it defaults to <b>HEAD</b>.</p> <p><i>&lt;tree-ish&gt;</i></p>
<p>Tree to checkout from (when paths are given). If not specified, the index will be used.</p><p>As a special case, you may use <i>&lt;rev-a&gt;</i><b>...</b><i>&lt;rev-b&gt;</i> as a shortcut for the merge base of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i> if there is exactly one merge base. You can leave out at most one of <i>&lt;rev-a&gt;</i> and <i>&lt;rev-b&gt;</i>, in which case it defaults to <b>HEAD</b>.</p> <p><b>--</b></p>
<p>Do not interpret any more arguments as options.</p>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>Limits the paths affected by the operation.</p><p>For more details, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>DETACHED HEAD</h2>
<p><b>HEAD</b> normally refers to a named branch (e.g. <b>master</b>). Meanwhile, each branch refers to a specific commit. Let’s look at a repo with three commits, one of them tagged, and with branch <b>master</b> checked out:</p>
 <pre>           HEAD (refers to branch 'master')
            |
            v
a---b---c  branch 'master' (refers to commit 'c')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>When a commit is created in this state, the branch is updated to refer to the new commit. Specifically, <b>git</b> <b>commit</b> creates a new commit <b>d</b>, whose parent is commit <b>c</b>, and then updates branch <b>master</b> to refer to new commit <b>d</b>. <b>HEAD</b> still refers to branch <b>master</b> and so indirectly now refers to commit <b>d</b>:</p>
 <pre>$ edit; git add; git commit
               HEAD (refers to branch 'master')
                |
                v
a---b---c---d  branch 'master' (refers to commit 'd')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>It is sometimes useful to be able to checkout a commit that is not at the tip of any named branch, or even to create a new commit that is not referenced by a named branch. Let’s look at what happens when we checkout commit <b>b</b> (here we show two ways this may be done):</p>
 <pre>$ git checkout v2.0  # or
$ git checkout master^^
   HEAD (refers to commit 'b')
    |
    v
a---b---c---d  branch 'master' (refers to commit 'd')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>Notice that regardless of which checkout command we use, <b>HEAD</b> now refers directly to commit <b>b</b>. This is known as being in detached <b>HEAD</b> state. It means simply that <b>HEAD</b> refers to a specific commit, as opposed to referring to a named branch. Let’s see what happens when we create a commit:</p>
 <pre>$ edit; git add; git commit
     HEAD (refers to commit 'e')
      |
      v
      e
     /
a---b---c---d  branch 'master' (refers to commit 'd')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>There is now a new commit <b>e</b>, but it is referenced only by <b>HEAD</b>. We can of course add yet another commit in this state:</p>
 <pre>$ edit; git add; git commit
         HEAD (refers to commit 'f')
          |
          v
      e---f
     /
a---b---c---d  branch 'master' (refers to commit 'd')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>In fact, we can perform all the normal Git operations. But, let’s look at what happens when we then checkout <b>master</b>:</p>
 <pre>$ git checkout master
               HEAD (refers to branch 'master')
      e---f     |
     /          v
a---b---c---d  branch 'master' (refers to commit 'd')
    ^
    |
  tag 'v2.0' (refers to commit 'b')</pre> 
<p>It is important to realize that at this point nothing refers to commit <b>f</b>. Eventually commit <b>f</b> (and by extension commit <b>e</b>) will be deleted by the routine Git garbage collection process, unless we create a reference before that happens. If we have not yet moved away from commit <b>f</b>, any of these will create a reference to it:</p>
 <pre>$ git checkout -b foo  # or &quot;git switch -c foo&quot;  <b>(1)</b>
$ git branch foo                                 <b>(2)</b>
$ git tag foo                                    <b>(3)</b></pre> 
<table> <tr> <td style="text-align: right;"><b>1.</b></td> <td>creates a new branch <b>foo</b>, which refers to commit <b>f</b>, and then updates <b>HEAD</b> to refer to branch <b>foo</b>. In other words, we’ll no longer be in detached <b>HEAD</b> state after this command.</td> </tr> <tr> <td style="text-align: right;"><b>2.</b></td> <td>similarly creates a new branch <b>foo</b>, which refers to commit <b>f</b>, but leaves <b>HEAD</b> detached.</td> </tr> <tr> <td style="text-align: right;"><b>3.</b></td> <td>creates a new tag <b>foo</b>, which refers to commit <b>f</b>, leaving <b>HEAD</b> detached.</td> </tr>
</table>
<p>If we have moved away from commit <b>f</b>, then we must first recover its object name (typically by using git reflog), and then we can create a reference to it. For example, to see the last two commits to which <b>HEAD</b> referred, we can use either of these commands:</p>
 <pre>$ git reflog -2 HEAD # or
$ git log -g -2 HEAD</pre>  <h2>ARGUMENT DISAMBIGUATION</h2>
<p>When you run <b>git</b> <b>checkout</b> <i>&lt;something&gt;</i>, Git tries to guess whether <i>&lt;something&gt;</i> is intended to be a branch, a commit, or a set of file(s), and then either switches to that branch or commit, or restores the specified files.</p>
<p>If there’s any ambiguity, Git will treat <i>&lt;something&gt;</i> as a branch or commit, but you can use the double dash <b>--</b> to force Git to treat the parameter as a list of files and/or directories, like this:</p>
 <pre>git checkout -- file.txt</pre>  <h2>EXAMPLES</h2> <h3>1. Paths</h3>
<p>The following sequence checks out the <b>master</b> branch, reverts the <b>Makefile</b> to two revisions back, deletes <b>hello.c</b> by mistake, and gets it back from the index.</p>
 <pre>$ git checkout master             <b>(1)</b>
$ git checkout master~2 Makefile  <b>(2)</b>
$ rm -f hello.c
$ git checkout hello.c            <b>(3)</b></pre> 
<table> <tr> <td style="text-align: right;"><b>1.</b></td> <td>switch branch</td> </tr> <tr> <td style="text-align: right;"><b>2.</b></td> <td>take a file out of another commit</td> </tr> <tr> <td style="text-align: right;"><b>3.</b></td> <td>restore <b>hello.c</b> from the index</td> </tr>
</table>
<p>If you want to check out <i>all</i> C source files out of the index, you can say</p>
 <pre>$ git checkout -- '*.c'</pre> 
<p>Note the quotes around <b>*.c</b>. The file <b>hello.c</b> will also be checked out, even though it is no longer in the working tree, because the file globbing is used to match entries in the index (not in the working tree by the shell).</p>
<p>If you have an unfortunate branch that is named <b>hello.c</b>, this step would be confused as an instruction to switch to that branch. You should instead write:</p>
 <pre>$ git checkout -- hello.c</pre>  <h3>2. Merge</h3>
<p>After working in the wrong branch, switching to the correct branch would be done using:</p>
 <pre>$ git checkout mytopic</pre> 
<p>However, your &quot;wrong&quot; branch and correct <b>mytopic</b> branch may differ in files that you have modified locally, in which case the above checkout would fail like this:</p>
 <pre>$ git checkout mytopic
error: You have local changes to 'frotz'; not switching branches.</pre> 
<p>You can give the <b>-m</b> flag to the command, which will carry your local changes to the new branch:</p>
 <pre>$ git checkout -m mytopic
Applied autostash.
Switched to branch 'mytopic'
The following paths have local changes:
M       frotz</pre> 
<p>After the switch, the local modifications are reapplied and are <i>not</i> registered in your index file, so <b>git</b> <b>diff</b> would show you what changes you made since the tip of the new branch.</p> <h3>3. Merge conflict</h3>
<p>When the <b>--merge</b> (<b>-m</b>) option is given and the local changes overlap with the changes in the branch we’re switching to, the changes are stashed and reapplied after the switch. If this process results in conflicts, the stash entry is saved and a message is printed:</p>
 <pre>$ git checkout -m mytopic
Your local changes are stashed, however applying them
resulted in conflicts.  You can either resolve the conflicts
and then discard the stash with &quot;git stash drop&quot;, or, if you
do not want to resolve them now, run &quot;git reset --hard&quot; and
apply the local changes later by running &quot;git stash pop&quot;.</pre>  <h2>CONFIGURATION</h2>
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
<p><b><a href="/docs/linux/man/1-git-switch/">git-switch</a></b>(1), <b><a href="/docs/linux/man/1-git-restore/">git-restore</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
