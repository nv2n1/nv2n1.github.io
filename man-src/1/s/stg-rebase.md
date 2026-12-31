---

title: "stg-rebase(1)"
name: "stg-rebase"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-rebase/"
description: "stg-rebase – Move the stack base to another point in history"
---

<p>stg-rebase – Move the stack base to another point in history</p> <h2>SYNOPSIS</h2>
<pre><code>stg rebase [OPTIONS] [committish]</code></pre><h2>DESCRIPTION</h2>
<p>Pop all patches from the current stack, move the stack base to the given new base and push the patches back.</p>
<p>Merge conflicts may arise when patches are being pushed-back onto the stack. If this occurs, resolve the conflicts and then continue the rebase with the following sequence:</p>
 <pre>stg add --update
stg refresh
stg goto top-patch</pre> <p>Or to skip the conflicting patch:</p>
 <pre>stg undo --hard
stg push next-patch..top-patch</pre> <h2>OPTIONS</h2>
<p>-i, --interactive</p>
<p>Interactively manipulate patches in editor</p>
<p>-n, --nopush</p>
<p>Do not push back patches after rebasing</p>
<p>-m, --merged</p>
<p>Check for patches that may have been merged upstream.</p><p>When pushing-back patches, each patch is checked to see if its changes already exist in the new stack base. If a patch’s changes are detected to have been merged, the patch will still exist in the stack, but become empty after the rebase operation.</p> <p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--autostash</p>
<p>Automatically create a temporary stash before the operation begins, and apply it after the operation completes. This allows a rebase to be performed on a dirty work tree. Note however that the final stash application may result in non-trivial conflicts.</p>
<p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <p>-x &lt;cmd&gt;, --exec=&lt;cmd&gt;</p>
<p>Execute the given shell command after each patch is successfully applied during the rebase operation. If the command fails (exits with non-zero status), the entire transaction is rolled back and no patches remain applied.</p><p>This option may be specified multiple times to run multiple commands in sequence after each patch.</p>
<p>This is similar to <b>git rebase --exec</b>, but note that stgit rolls back the entire operation on failure rather than leaving you at the failing point.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
