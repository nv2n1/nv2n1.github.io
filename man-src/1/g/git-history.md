---
title: "git-history(1)"
name: "git-history"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-history/"
description: "git-history – EXPERIMENTAL: Rewrite history"
---

<p>git-history – EXPERIMENTAL: Rewrite history</p> <h2>SYNOPSIS</h2>
<pre><code>git history fixup &lt;commit&gt; [--dry-run] [--update-refs=(branches|head)] [--reedit-message] [--empty=(drop|keep|abort)]
git history reword &lt;commit&gt; [--dry-run] [--update-refs=(branches|head)]
git history split &lt;commit&gt; [--dry-run] [--update-refs=(branches|head)] [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Rewrite history by rearranging or modifying specific commits in the history.</p>
<p>THIS COMMAND IS EXPERIMENTAL. THE BEHAVIOR MAY CHANGE.</p>
<p>This command is related to <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) in that both commands can be used to rewrite history. There are a couple of major differences though:</p>

<p>•Most subcommands of <b>git-history</b>(1) can work in a bare repository as they do not need to touch either the index or the worktree. The <b>fixup</b> subcommand is an exception to this, as it reads staged changes from the index.</p>

<p>•<b>git-history</b>(1) does not execute any <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) at the current point in time. This may change in the future.</p>

<p>•<b>git-history</b>(1) by default updates all branches that are descendants of the original commit to point to the rewritten commit.</p>
<p>Overall, <b>git-history</b>(1) aims to provide a more opinionated way to modify your commit history that is simpler to use compared to <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) in general.</p>
<p>Use <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) if you want to reapply a range of commits onto a different base, or interactive rebases if you want to edit a range of commits at once.</p> <h2>LIMITATIONS</h2>
<p>This command does not (yet) work with histories that contain merges. You should use <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) with the <b>--rebase-merges</b> flag instead.</p>
<p>Furthermore, the command does not support operations that can result in merge conflicts. This limitation is by design as history rewrites are not intended to be stateful operations. The limitation can be lifted once (if) Git learns about first-class conflicts.</p>
<p>When using <b>fixup</b> with <b>--empty=drop</b>, dropping the root commit is not yet supported.</p> <h2>COMMANDS</h2>
<p>The following commands are available to rewrite history in different ways:</p>
<p><b>fixup</b> <i>&lt;commit&gt;</i></p>
<p>Apply the currently staged changes to the specified commit. This is similar in nature to <b>git</b> <b>commit</b> <b>--fixup=</b><i>&lt;commit&gt;</i> followed by <b>git</b> <b>rebase</b> <b>--autosquash</b> <i>&lt;commit&gt;</i><b>~</b>. Changes are applied to the target commit by performing a three-way merge between the HEAD commit, the target commit and the tree generated from staged changes.</p><p>The commit message and authorship of the target commit are preserved by default, unless you specify <b>--reedit-message</b>.</p>
<p>If applying the staged changes would result in a conflict, the command aborts with an error. All branches that are descendants of the original commit are updated to point to the rewritten history.</p> <p><b>reword</b> <i>&lt;commit&gt;</i></p>
<p>Rewrite the commit message of the specified commit. All the other details of this commit remain unchanged. This command will spawn an editor with the current message of that commit.</p>
<p><b>split</b> <i>&lt;commit&gt;</i> [<b>--</b>] [<i>&lt;pathspec&gt;</i>...]</p>
<p>Interactively split up &lt;commit&gt; into two commits by choosing hunks introduced by it that will be moved into the new split-out commit. These hunks will then be written into a new commit that becomes the parent of the previous commit. The original commit stays intact, except that its parent will be the newly split-out commit.</p><p>The commit messages of the split-up commits will be asked for by launching the configured editor. Authorship of the commit will be the same as for the original commit.</p>
<p>If passed, <i>&lt;pathspec&gt;</i> can be used to limit which changes shall be split out of the original commit. Files not matching any of the pathspecs will remain part of the original commit. For more details, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p>
<p>It is invalid to select either all or no hunks, as that would lead to one of the commits becoming empty.</p> <h2>OPTIONS</h2>
<p><b>--dry-run</b></p>
<p>Do not update any references, but instead print any ref updates in a format that can be consumed by <b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1). Necessary new objects will be written into the repository, so applying these printed ref updates is generally safe.</p>
<p><b>--reedit-message</b></p>
<p>Open an editor to modify the target commit’s message.</p>
<p><b>--empty=</b>(<b>drop</b>|<b>keep</b>|<b>abort</b>)</p>
<p>Control what happens when a commit becomes empty as a result of the fixup. This can happen in two situations:</p>
<p>•The fixup target itself becomes empty because the staged changes exactly cancel out all changes introduced by that commit.</p>

<p>•A descendant commit becomes empty during replay because it introduced the same change that was just fixed up into an ancestor.</p>
<p>With <b>drop</b> (the default), empty commits are removed from the rewritten history. Descendants of a dropped target commit are replayed directly onto the target’s parent. Note that dropping the root commit is not supported; see LIMITATIONS.</p>
<p>With <b>keep</b>, empty commits are retained in the rewritten history as-is.</p>
<p>With <b>abort</b>, the command stops with an error if any commit would become empty.</p> <p><b>--update-refs=</b>(<b>branches</b>|<b>head</b>)</p>
<p>Control which references will be updated by the command, if any. With <b>branches</b>, all local branches that point to commits which are descendants of the original commit will be rewritten. With <b>head</b>, only the current <b>HEAD</b> reference will be rewritten. Defaults to <b>branches</b>.</p> <h2>EXAMPLES</h2> <h3>Fixup a commit</h3> <pre>$ git log --oneline --stat
abc1234 (HEAD -&gt; main) third
 third.txt | 1 +
def5678 second
 second.txt | 1 +
ghi9012 first
 first.txt | 1 +
$ echo &quot;change&quot; &gt;&gt;unrelated.txt
$ git add unrelated.txt
$ git history fixup ghi9012
$ git log --oneline --stat
jkl3456 (HEAD -&gt; main) third
 third.txt | 1 +
mno7890 second
 second.txt | 1 +
pqr1234 first
 first.txt     | 1 +
 unrelated.txt | 1 +</pre> 
<p>The staged addition of <b>unrelated.txt</b> has been incorporated into the <b>first</b> commit. All descendant commits have been replayed on top of the rewritten history.</p> <h3>Split a commit</h3> <pre>$ git log --stat --oneline
3f81232 (HEAD -&gt; main) original
 bar | 1 +
 foo | 1 +
 2 files changed, 2 insertions(+)
$ git history split HEAD
diff --git a/bar b/bar
new file mode 100644
index 0000000..5716ca5
--- /dev/null
+++ b/bar
@@ -0,0 +1 @@
+bar
(1/1) Stage addition [y,n,q,a,d,p,?]? y
diff --git a/foo b/foo
new file mode 100644
index 0000000..257cc56
--- /dev/null
+++ b/foo
@@ -0,0 +1 @@
+foo
(1/1) Stage addition [y,n,q,a,d,p,?]? n
$ git log --stat --oneline
7cebe64 (HEAD -&gt; main) original
 foo | 1 +
 1 file changed, 1 insertion(+)
d1582f3 split-out commit
 bar | 1 +
 1 file changed, 1 insertion(+)</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
