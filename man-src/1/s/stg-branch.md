---

title: "stg-branch(1)"
name: "stg-branch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-branch/"
description: "stg-branch – Branch operations: switch, list, create, rename, delete, ..."
---

<p>stg-branch – Branch operations: switch, list, create, rename, delete, ...</p> <h2>SYNOPSIS</h2>
<pre><code>stg branch
stg branch [--merge] &lt;branch&gt;
stg branch {--list,-l}
stg branch {--create,-c} &lt;new-branch&gt; [committish]
stg branch {--clone,-C} [new-branch]
stg branch {--rename,-r} [old-name] &lt;new-name&gt;
stg branch {--protect,-p} [branch]
stg branch {--unprotect,-u} [branch]
stg branch {--delete,-D} [--force] [branch]
stg branch --cleanup [--force] [branch]
stg branch {--describe,-d} &lt;description&gt; [branch]</code></pre><h2>DESCRIPTION</h2>
<p>Create, clone, switch, rename, or delete StGit-enabled branches.</p>
<p>With no arguments, the current branch is printed to stdout.</p>
<p>With a single argument, switch to the named branch.</p>
<p>StGit supports specifying a branch using the <b>@{-&lt;n&gt;}</b> syntax supported by git, including <b>-</b> as a synonym for <b>@{-1}</b>. Thus <b>stg branch -</b> may be used to switch to the last checked-out HEAD. Note that <b>@{-&lt;n&gt;}</b> refers to the &lt;n&gt;th last HEAD, which is not necessarily a local branch. Using an <b>@{-&lt;n&gt;}</b> value that refers to anything but a local branch will result in an error.</p> <h2>COMMANDS</h2>
<p>--list</p>
<p>List each branch in the current repository along with its description, if any. The current branch is prefixed with <i>&gt;</i>. Branches initialized with StGit stacks are prefixed with <i>s</i>. Protected branches are prefixed with <i>p</i>.</p>
<p>--create</p>
<p>Create and switch to a new branch. The new branch is initialized as a StGit patch stack. The new branch will be based on the current HEAD, by default, unless an optional committish provided for the base.</p><p>StGit attempts to detect the branch from which the new branch forked, as well as the remote repository of that parent branch such that <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) will pull from the correct remote branch. A warning will be printed if the parent branch cannot be determined.</p> <p>--clone</p>
<p>Clone the current branch as &lt;new-branch&gt;, if specified, or using the current branch name with a timestamp.</p><p>The description of the new branch will indicate it is a clone of the current branch. The parent information of the new branch is copied from the current branch.</p> <p>--rename</p>
<p>Rename an existing branch</p>
<p>--protect</p>
<p>Prevent StGit from modifying a branch</p>
<p>--unprotect</p>
<p>Allow StGit to modify a previously protected branch</p>
<p>--delete</p>
<p>Delete a branch.</p><p>The branch will not be deleted if there are any patches remaining unless the <i>--force</i> option is provided.</p>
<p>If the current branch is selected for deletion, its parent branch must be configured and the worktree must be clean. The parent branch will be checked-out after the current branch is deleted.</p>
<p>A protected branch may not be deleted; it must be unprotected first.</p> <p>--cleanup</p>
<p>Remove StGit patch stack from branch. The operation will be refused if any patches remain, unless the <i>--force</i> option is provided.</p><p>A protected branch will not be cleaned up; it must be unprotected first.</p>
<p>A cleaned up branch may be reinitialized using <b><a href="/docs/linux/man/1-stg-init/">stg-init</a></b>(1).</p> <p>--describe</p>
<p>Set the branch description</p> <h2>OPTIONS</h2>
<p>--merge</p>
<p>Merge work tree changes into the other branch</p> <h3>--DELETE OPTIONS</h3>
<p>--force</p>
<p>Force deletion even if branch has patches</p> <h3>--CLEANUP OPTIONS</h3>
<p>--force</p>
<p>Force clean up even if branch has patches</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
