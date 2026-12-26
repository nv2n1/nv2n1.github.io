---

title: "git-stash(1)"
name: "git-stash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-stash/"
description: "git-stash – Stash the changes in a dirty working directory away"
---

<p>git-stash – Stash the changes in a dirty working directory away</p> <h2>SYNOPSIS</h2>
<pre><code>git stash list [&lt;log-options&gt;]
git stash show [-u | --include-untracked | --only-untracked] [&lt;diff-options&gt;] [&lt;stash&gt;]
git stash drop [-q | --quiet] [&lt;stash&gt;]
git stash pop [--index] [-q | --quiet] [&lt;stash&gt;]
git stash apply [--index] [-q | --quiet] [--label-ours=&lt;label&gt;] [--label-theirs=&lt;label&gt;] [--label-base=&lt;label&gt;] [&lt;stash&gt;]
git stash branch &lt;branchname&gt; [&lt;stash&gt;]
git stash [push] [-p | --patch] [-S | --staged] [-k | --[no-]keep-index] [-q | --quiet]
             [-u | --include-untracked] [-a | --all] [(-m | --message) &lt;message&gt;]
             [--pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]]
             [--] [&lt;pathspec&gt;...]
git stash save [-p | --patch] [-S | --staged] [-k | --[no-]keep-index] [-q | --quiet]
           [-u | --include-untracked] [-a | --all] [&lt;message&gt;]
git stash clear
git stash create [&lt;message&gt;]
git stash store [(-m | --message) &lt;message&gt;] [-q | --quiet] &lt;commit&gt;
git stash export (--print | --to-ref &lt;ref&gt;) [&lt;stash&gt;...]
git stash import &lt;commit&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>git</b> <b>stash</b> when you want to record the current state of the working directory and the index, but want to go back to a clean working directory. The command saves your local modifications away and reverts the working directory to match the <b>HEAD</b> commit.</p>
<p>The modifications stashed away by this command can be listed with <b>git</b> <b>stash</b> <b>list</b>, inspected with <b>git</b> <b>stash</b> <b>show</b>, and restored (potentially on top of a different commit) with <b>git</b> <b>stash</b> <b>apply</b>. Calling <b>git</b> <b>stash</b> without any arguments is equivalent to <b>git</b> <b>stash</b> <b>push</b>. A stash is by default listed as &quot;WIP on <i>&lt;branchname&gt;</i> ...&quot;, but you can give a more descriptive message on the command line when you create one.</p>
<p>The latest stash you created is stored in <b>refs/stash</b>; older stashes are found in the reflog of this reference and can be named using the usual reflog syntax (e.g. <b>stash@</b>{0} is the most recently created stash, <b>stash@</b>{1} is the one before it, <b>stash@</b>{2.hours.ago} is also possible). Stashes may also be referenced by specifying just the stash index (e.g. the integer <i>&lt;n&gt;</i> is equivalent to <b>stash@</b>{<i>&lt;n&gt;</i>}).</p> <h2>COMMANDS</h2>
<p><b>push</b> [<b>-p</b> | <b>--patch</b>] [<b>-S</b> | <b>--staged</b>] [<b>-k</b> | <b>--</b>[<b>no-</b>]<b>keep-index</b>] [<b>-u</b> | <b>--include-untracked</b>] [ <b>-a</b> | <b>--all</b>] [<b>-q</b> | <b>--quiet</b>] [(<b>-m</b>|<b>--message</b>) <i>&lt;message&gt;</i>] [<b>--pathspec-from-file=</b><i>&lt;file&gt;</i> [<b>--pathspec-file-nul</b>]] [<b>--</b>] [<i>&lt;pathspec&gt;</i>...]</p>
<p>Save your local modifications to a new <i>stash entry</i> and roll them back to <b>HEAD</b> (in the working tree and in the index). The <i>&lt;message&gt;</i> part is optional and gives the description along with the stashed state.</p><p>For quickly making a snapshot, you can omit &quot;push&quot;. In this mode, pathspec elements are only allowed after a double hyphen <b>--</b> to prevent a misspelled subcommand from making an unwanted stash entry.</p> <p><b>save</b> [<b>-p</b> | <b>--patch</b>] [<b>-S</b> | <b>--staged</b>] [<b>-k</b> | <b>--</b>[<b>no-</b>]<b>keep-index</b>] [<b>-u</b> | <b>--include-untracked</b>] [<b>-a</b> | <b>--all</b>] [<b>-q</b> | <b>--quiet</b>] [<i>&lt;message&gt;</i>]</p>
<p>This option is deprecated in favour of <i>git stash push</i>. It differs from &quot;stash push&quot; in that it cannot take pathspec. Instead, all non-option arguments are concatenated to form the stash message.</p>
<p><b>list</b> [<i>&lt;log-options&gt;</i>]</p>
<p>List the stash entries that you currently have. Each <i>stash entry</i> is listed with its name (e.g. <b>stash@</b>{0} is the latest entry, <b>stash@</b>{1} is the one before, etc.), the name of the branch that was current when the entry was made, and a short description of the commit the entry was based on.</p> <pre>stash@{0}: WIP on submit: 6ebd0e2... Update git-stash documentation
stash@{1}: On master: 9cc0589... Add git-stash</pre> <p>The command takes options applicable to the <i>git log</i> command to control what is shown and how. See <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p> <p><b>show</b> [<b>-u</b> | <b>--include-untracked</b> | <b>--only-untracked</b>] [<i>&lt;diff-options&gt;</i>] [<i>&lt;stash&gt;</i>]</p>
<p>Show the changes recorded in the stash entry as a diff between the stashed contents and the commit back when the stash entry was first created. By default, the command shows the diffstat, but it will accept any format known to <i>git diff</i> (e.g., <b>git</b> <b>stash</b> <b>show</b> <b>-p</b> <b>stash@</b>{1} to view the second most recent entry in patch form). If no <i>&lt;diff-option&gt;</i> is provided, the default behavior will be given by the <b>stash.showStat</b>, and <b>stash.showPatch</b> config variables. You can also use <b>stash.showIncludeUntracked</b> to set whether <b>--include-untracked</b> is enabled by default.</p>
<p><b>pop</b> [<b>--index</b>] [<b>-q</b> | <b>--quiet</b>] [<i>&lt;stash&gt;</i>]</p>
<p>Remove a single stashed state from the stash list and apply it on top of the current working tree state, i.e., do the inverse operation of <b>git</b> <b>stash</b> <b>push</b>. The working directory must match the index.</p><p>Applying the state can fail with conflicts; in this case, it is not removed from the stash list. You need to resolve the conflicts by hand and call <b>git</b> <b>stash</b> <b>drop</b> manually afterwards.</p> <p><b>apply</b> [<b>--index</b>] [<b>-q</b> | <b>--quiet</b>] [<i>&lt;stash&gt;</i>]</p>
<p>Like <b>pop</b>, but do not remove the state from the stash list. Unlike <b>pop</b>, <i>&lt;stash&gt;</i> may be any commit that looks like a commit created by <b>stash</b> <b>push</b> or <b>stash</b> <b>create</b>.</p>
<p><b>branch</b> <i>&lt;branchname&gt;</i> [<i>&lt;stash&gt;</i>]</p>
<p>Creates and checks out a new branch named <i>&lt;branchname&gt;</i> starting from the commit at which the <i>&lt;stash&gt;</i> was originally created, applies the changes recorded in <i>&lt;stash&gt;</i> to the new working tree and index. If that succeeds, and <i>&lt;stash&gt;</i> is a reference of the form <b>stash@</b>{<i>&lt;revision&gt;</i>}, it then drops the <i>&lt;stash&gt;</i>.</p><p>This is useful if the branch on which you ran <b>git</b> <b>stash</b> <b>push</b> has changed enough that <b>git</b> <b>stash</b> <b>apply</b> fails due to conflicts. Since the stash entry is applied on top of the commit that was HEAD at the time <b>git</b> <b>stash</b> was run, it restores the originally stashed state with no conflicts.</p> <p><b>clear</b></p>
<p>Remove all the stash entries. Note that those entries will then be subject to pruning, and may be impossible to recover (see <i>EXAMPLES</i> below for a possible strategy).</p>
<p><b>drop</b> [<b>-q</b> | <b>--quiet</b>] [<i>&lt;stash&gt;</i>]</p>
<p>Remove a single stash entry from the list of stash entries.</p>
<p><b>create</b></p>
<p>Create a stash entry (which is a regular commit object) and return its object name, without storing it anywhere in the ref namespace. This is intended to be useful for scripts. It is probably not the command you want to use; see &quot;push&quot; above.</p>
<p><b>store</b></p>
<p>Store a given stash created via <i>git stash create</i> (which is a dangling merge commit) in the stash ref, updating the stash reflog. This is intended to be useful for scripts. It is probably not the command you want to use; see &quot;push&quot; above.</p>
<p><b>export</b> ( <b>--print</b> | <b>--to-ref</b> <i>&lt;ref&gt;</i> ) [<i>&lt;stash&gt;</i>...]</p>
<p>Export the specified stashes, or all of them if none are specified, to a chain of commits which can be transferred using the normal fetch and push mechanisms, then imported using the <b>import</b> subcommand.</p>
<p><b>import</b> <i>&lt;commit&gt;</i></p>
<p>Import the specified stashes from the specified commit, which must have been created by <b>export</b>, and add them to the list of stashes. To replace the existing stashes, use <b>clear</b> first.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>This option is only valid for <b>push</b> and <b>save</b> commands.</p><p>All ignored and untracked files are also stashed and then cleaned up with <b>git</b> <b>clean</b>.</p> <p><b>-u</b>, <b>--include-untracked</b>, <b>--no-include-untracked</b></p>
<p>When used with the <b>push</b> and <b>save</b> commands, all untracked files are also stashed and then cleaned up with <b>git</b> <b>clean</b>.</p><p>When used with the <b>show</b> command, show the untracked files in the stash entry as part of the diff.</p> <p><b>--only-untracked</b></p>
<p>This option is only valid for the <b>show</b> command.</p><p>Show only the untracked files in the stash entry as part of the diff.</p> <p><b>--index</b></p>
<p>This option is only valid for <b>pop</b> and <b>apply</b> commands.</p><p>Tries to reinstate not only the working tree’s changes, but also the index’s ones. However, this can fail, when you have conflicts (which are stored in the index, where you therefore can no longer apply the changes as they were originally).</p> <p><b>--label-ours=</b><i>&lt;label&gt;</i>, <b>--label-theirs=</b><i>&lt;label&gt;</i>, <b>--label-base=</b><i>&lt;label&gt;</i></p>
<p>These options are only valid for the <b>apply</b> command.</p><p>Use the given labels in conflict markers instead of the default &quot;Updated upstream&quot;, &quot;Stashed changes&quot;, and &quot;Stash base&quot;. <b>--label-base</b> only has an effect with merge.conflictStyle=diff3.</p> <p><b>-k</b>, <b>--keep-index</b>, <b>--no-keep-index</b></p>
<p>This option is only valid for <b>push</b> and <b>save</b> commands.</p><p>All changes already added to the index are left intact.</p> <p><b>-p</b>, <b>--patch</b></p>
<p>This option is only valid for <b>push</b> and <b>save</b> commands.</p><p>Interactively select hunks from the diff between HEAD and the working tree to be stashed. The stash entry is constructed such that its index state is the same as the index state of your repository, and its worktree contains only the changes you selected interactively. The selected changes are then rolled back from your worktree. See the “Interactive Mode” section of <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) to learn how to operate the <b>--patch</b> mode.</p>
<p>The <b>--patch</b> option implies <b>--keep-index</b>. You can use <b>--no-keep-index</b> to override this.</p> <p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident).</p>
<p><b>--inter-hunk-context=</b><i>&lt;n&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>-S</b>, <b>--staged</b></p>
<p>This option is only valid for <b>push</b> and <b>save</b> commands.</p><p>Stash only the changes that are currently staged. This is similar to basic <b>git</b> <b>commit</b> except the state is committed to the stash instead of current branch.</p>
<p>The <b>--patch</b> option has priority over this one.</p> <p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>This option is only valid for <b>push</b> command.</p><p>Pathspec is passed in <i>&lt;file&gt;</i> instead of commandline args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by LF or CR/LF. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p> <p><b>--pathspec-file-nul</b></p>
<p>This option is only valid for <b>push</b> command.</p><p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with NUL character and all other characters are taken literally (including newlines and quotes).</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>This option is only valid for <b>apply</b>, <b>drop</b>, <b>pop</b>, <b>push</b>, <b>save</b>, <b>store</b> commands.</p><p>Quiet, suppress feedback messages.</p> <p><b>--print</b></p>
<p>This option is only valid for the <b>export</b> command.</p><p>Create the chain of commits representing the exported stashes without storing it anywhere in the ref namespace and print the object ID to standard output. This is designed for scripts.</p> <p><b>--to-ref</b></p>
<p>This option is only valid for the <b>export</b> command.</p><p>Create the chain of commits representing the exported stashes and store it to the specified ref.</p> <p><b>--</b></p>
<p>This option is only valid for <b>push</b> command.</p><p>Separates pathspec from options for disambiguation purposes.</p> <p><i>&lt;pathspec&gt;</i>...</p>
<p>This option is only valid for <b>push</b> command.</p><p>The new stash entry records the modified states only for the files that match the pathspec. The index entries and working tree files are then rolled back to the state in HEAD only for these files, too, leaving files that do not match the pathspec intact.</p>
<p>For more details, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <p><i>&lt;stash&gt;</i></p>
<p>This option is only valid for <b>apply</b>, <b>branch</b>, <b>drop</b>, <b>pop</b>, <b>show</b>, and <b>export</b> commands.</p><p>A reference of the form <b>stash@</b>{<i>&lt;revision&gt;</i>}. When no <i>&lt;stash&gt;</i> is given, the latest stash is assumed (that is, <b>stash@</b>{0}).</p> <h2>DISCUSSION</h2>
<p>A stash entry is represented as a commit whose tree records the state of the working directory, and its first parent is the commit at <b>HEAD</b> when the entry was created. The tree of the second parent records the state of the index when the entry is made, and it is made a child of the <b>HEAD</b> commit. The ancestry graph looks like this:</p>
 <pre>       .----W
      /    /
-----H----I</pre> <p>where <b>H</b> is the <b>HEAD</b> commit, <b>I</b> is a commit that records the state of the index, and <b>W</b> is a commit that records the state of the working tree.</p> <h2>EXAMPLES</h2>
<p>Pulling into a dirty tree</p>
<p>When you are in the middle of something, you learn that there are upstream changes that are possibly relevant to what you are doing. When your local changes do not conflict with the changes in the upstream, a simple <b>git</b> <b>pull</b> will let you move forward.</p><p>However, there are cases in which your local changes do conflict with the upstream changes, and <b>git</b> <b>pull</b> refuses to overwrite your changes. In such a case, you can stash your changes away, perform a pull, and then unstash, like this:</p>
 <pre>$ git pull
 ...
file foobar not up to date, cannot merge.
$ git stash
$ git pull
$ git stash pop</pre>  <p>Interrupted workflow</p>
<p>When you are in the middle of something, your boss comes in and demands that you fix something immediately. Traditionally, you would make a commit to a temporary branch to store your changes away, and return to your original branch to make the emergency fix, like this:</p> <pre># ... hack hack hack ...
$ git switch -c my_wip
$ git commit -a -m &quot;WIP&quot;
$ git switch master
$ edit emergency fix
$ git commit -a -m &quot;Fix in a hurry&quot;
$ git switch my_wip
$ git reset --soft HEAD^
# ... continue hacking ...</pre> <p>You can use <i>git stash</i> to simplify the above, like this:</p>
 <pre># ... hack hack hack ...
$ git stash
$ edit emergency fix
$ git commit -a -m &quot;Fix in a hurry&quot;
$ git stash pop
# ... continue hacking ...</pre>  <p>Testing partial commits</p>
<p>You can use <b>git</b> <b>stash</b> <b>push</b> <b>--keep-index</b> when you want to make two or more commits out of the changes in the work tree, and you want to test each change before committing:</p> <pre># ... hack hack hack ...
$ git add --patch foo            # add just first part to the index
$ git stash push --keep-index    # save all other changes to the stash
$ edit/build/test first part
$ git commit -m 'First part'     # commit fully tested change
$ git stash pop                  # prepare to work on all other changes
# ... repeat above five steps until one commit remains ...
$ edit/build/test remaining parts
$ git commit foo -m 'Remaining parts'</pre>  <p>Saving unrelated changes for future use</p>
<p>When you are in the middle of massive changes and you find some unrelated issue that you don’t want to forget to fix, you can do the change(s), stage them, and use <b>git</b> <b>stash</b> <b>push</b> <b>--staged</b> to stash them out for future use. This is similar to committing the staged changes, only the commit ends-up being in the stash and not on the current branch.</p> <pre># ... hack hack hack ...
$ git add --patch foo           # add unrelated changes to the index
$ git stash push --staged       # save these changes to the stash
# ... hack hack hack, finish current changes ...
$ git commit -m 'Massive'       # commit fully tested changes
$ git switch fixup-branch       # switch to another branch
$ git stash pop                 # to finish work on the saved changes</pre>  <p>Recovering stash entries that were cleared/dropped erroneously</p>
<p>If you mistakenly drop or clear stash entries, they cannot be recovered through the normal safety mechanisms. However, you can try the following incantation to get a list of stash entries that are still in your repository, but not reachable any more:</p> <pre>git fsck --unreachable |
grep commit | cut -d\  -f3 |
xargs git log --merges --no-walk --grep=WIP</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>stash.index</b></p>
<p>If this is set to true, <b>git</b> <b>stash</b> <b>apply</b> and <b>git</b> <b>stash</b> <b>pop</b> will behave as if <b>--index</b> was supplied. Defaults to false.</p>
<p><b>stash.showIncludeUntracked</b></p>
<p>If this is set to true, the <b>git</b> <b>stash</b> <b>show</b> command will show the untracked files of a stash entry. Defaults to false.</p>
<p><b>stash.showPatch</b></p>
<p>If this is set to true, the <b>git</b> <b>stash</b> <b>show</b> command without an option will show the stash entry in patch form. Defaults to false.</p>
<p><b>stash.showStat</b></p>
<p>If this is set to true, the <b>git</b> <b>stash</b> <b>show</b> command without an option will show a diffstat of the stash entry. Defaults to true.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1), <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1), <b><a href="/docs/linux/man/1-git-reflog/">git-reflog</a></b>(1), <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1), <b><a href="/docs/linux/man/1-git-switch/">git-switch</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
