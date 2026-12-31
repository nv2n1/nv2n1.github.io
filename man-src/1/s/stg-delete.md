---

title: "stg-delete(1)"
name: "stg-delete"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-delete/"
description: "stg-delete – Delete patches"
---

<p>stg-delete – Delete patches</p> <h2>SYNOPSIS</h2>
<pre><code>stg delete [OPTIONS] [&lt;patch&gt;...]
stg delete [OPTIONS] [-A] [-U] [-H]
stg delete [OPTIONS] --all
stg delete [OPTIONS] --top</code></pre><h2>DESCRIPTION</h2>
<p>Delete patches</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<p>Delete all patches</p>
<p>-A, --applied</p>
<p>Delete the applied patches</p>
<p>-U, --unapplied</p>
<p>Delete the unapplied patches</p>
<p>-H, --hidden</p>
<p>Delete the hidden patches</p>
<p>-t, --top</p>
<p>Delete topmost patch</p>
<p>--spill</p>
<p>Delete the patches, but without modifying the index and worktree. This only works when deleting applied patches at the top of the stack. The effect is to &quot;spill&quot; the patch contents into the index and worktree.</p><p>This can be useful for splitting a patch into smaller pieces.</p> <p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
