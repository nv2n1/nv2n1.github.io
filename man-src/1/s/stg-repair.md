---

title: "stg-repair(1)"
name: "stg-repair"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-repair/"
description: "stg-repair – Repair stack after branch is modified with git commands"
---

<p>stg-repair – Repair stack after branch is modified with git commands</p> <h2>SYNOPSIS</h2>
<pre><code>stg repair [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>If a branch with a StGit stack is modified with certain git commands such as <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1), <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1), <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1), or <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1), the StGit stack metadata will become inconsistent with the branch state. There are a few options for resolving this kind of situation:</p>

<p>1.Use <b><a href="/docs/linux/man/1-stg-undo/">stg-undo</a></b>(1) to undo the effect of the git commands. Or similarly use <b><a href="/docs/linux/man/1-stg-reset/">stg-reset</a></b>(1) to reset the stack/branch to any previous stack state.</p>

<p>2.Use <b>stg repair</b>. This will repair the StGit stack metadata to accommodate the modifications to the branch made by the git commands. Specifically, it will do the following:</p>
<p>•If regular git commits were made on top of the stack of StGit patches (i.e. by using plain <b>git commit</b>), <b>stg repair</b> will convert those commits to StGit patches, preserving their content.</p>

<p>•However, merge commits cannot become patches. So if a merge was committed on top of the stack, <b>stg repair</b> will mark all patches below the merge commit as unapplied, since they are no longer reachable. An alternative when this is not the desired behavior is to use <b>stg undo</b> to first get rid of the offending merge and then run <b>stg repair</b> again.</p>

<p>•The applied patches are supposed to be precisely those that are reachable from the branch head. If, for example, <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1) was used to move the head, some applied patches may no longer be reachable and some unapplied patches may have become reachable. In this case, <b>stg repair</b> will correct the applied/unapplied state of such patches.</p> <p><b>stg repair</b> will repair these inconsistencies reliably, so there are valid workflows where git commands are used followed by <b>stg repair</b>. For example, new patches can be created by first making commits with a graphical commit tool and then running <b>stg repair</b> to convert those commits into patches.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
