---

title: "stg-push(1)"
name: "stg-push"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-push/"
description: "stg-push – Push (apply) one or more unapplied patches"
---

<p>stg-push – Push (apply) one or more unapplied patches</p> <h2>SYNOPSIS</h2>
<pre><code>stg push [OPTIONS] [patch]...
stg push [OPTIONS] -n &lt;number&gt;
stg push [OPTIONS] --all</code></pre><h2>DESCRIPTION</h2>
<p>Push one or more unapplied patches from the series onto the stack.</p>
<p>By default, the first unapplied patch is pushed.</p>
<p>Unapplied patches may be pushed in arbitrary order, but out of order pushes may result in merge conflicts. If there are conflicts while pushing a patch, the conflicts are written to the work tree and the push command halts. Conflicts may then be resolved using the normal Git methods, or alternatively the push may be undone using <b><a href="/docs/linux/man/1-stg-undo/">stg-undo</a></b>(1).</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<p>Push all unapplied patches</p>
<p>-n &lt;n&gt;, --number=&lt;n&gt;</p>
<p>Push the specified number of patches.</p><p>A negative number indicates to push all but that number of patches</p> <p>--reverse</p>
<p>Push the patches in reverse order</p>
<p>--noapply</p>
<p>Reorder patches by pushing without applying</p>
<p>--set-tree</p>
<p>Push patches keeping their original trees.</p><p>For each patch pushed, instead of performing a merge, the patch is pushed such the resulting tree will be identical to the tree associated with the patch.</p>
<p>This can be useful when splitting a patch by first popping the patch and creating a new patch with some of the changes. Pushing the original patch with <i>--set-tree</i> will avoid conflicts and only the remaining changes will be in the patch.</p> <p>-k, --keep</p>
<p>Keep the local changes</p>
<p>-m, --merged</p>
<p>Check for patches merged upstream</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
