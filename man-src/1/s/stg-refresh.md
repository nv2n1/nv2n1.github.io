---

title: "stg-refresh(1)"
name: "stg-refresh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-refresh/"
description: "stg-refresh – Incorporate worktree changes into current patch"
---

<p>stg-refresh – Incorporate worktree changes into current patch</p> <h2>SYNOPSIS</h2>
<pre><code>stg refresh [OPTIONS] [path]...</code></pre><h2>DESCRIPTION</h2>
<p>Include the latest work tree and index changes in the current patch. This command generates a new git commit object for the patch; the old commit is no longer visible.</p>
<p>Refresh will warn if the index is dirty, and require use of either the <i>--index</i> or <i>--force</i> options to override this check. This is to prevent accidental full refresh when only some changes were staged using git add interactive mode.</p>
<p>You may optionally list one or more files or directories relative to the current working directory; if you do, only matching files will be updated.</p>
<p>Behind the scenes, stg refresh first creates a new temporary patch with your updates, and then merges that patch into the patch you asked to have refreshed. If you asked to refresh a patch other than the topmost patch, there can be conflicts; in that case, the temporary patch will be left for you to take care of, for example with stg squash.</p>
<p>The creation of the temporary patch is recorded in a separate entry in the patch stack log; this means that one undo step will undo the merge between the other patch and the temp patch, and two undo steps will additionally get rid of the temp patch.</p> <h2>OPTIONS</h2>
<p>-u, --update</p>
<p>Only update the current patch files</p>
<p>-i, --index</p>
<p>Instead of setting the patch top to the current contents of the worktree, set it to the current contents of the index.</p>
<p>-F, --force</p>
<p>Instead of warning the user when some work has already been staged (such as with git add interactive mode) force a full refresh.</p>
<p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <p>-p &lt;patch&gt;, --patch=&lt;patch&gt;</p>
<p>Refresh (applied) &lt;patch&gt; instead of the top patch</p>
<p>-a &lt;note&gt;, --annotate=&lt;note&gt;</p>
<p>Annotate the patch log entry with &lt;note&gt;</p>
<p>--submodules</p>
<p>Include submodules in patch content</p>
<p>--no-submodules</p>
<p>Exclude submodules in patch content</p>
<p>-e, --edit</p>
<p>Invoke editor for patch description</p>
<p>-d, --diff</p>
<p>Show diff when editing patch description</p>
<p>-m &lt;message&gt;, --message=&lt;message&gt;</p>
<p>Use message instead of invoking the editor</p>
<p>-f &lt;path&gt;, --file=&lt;path&gt;</p>
<p>Use the contents of file instead of invoking the editor. Use &quot;-&quot; to read from stdin.</p>
<p>--no-verify</p>
<p>Disable commit-msg hook</p>
<p>-s[=&lt;value&gt;], --signoff[=&lt;value&gt;]</p>
<p>Add &quot;Signed-off-by&quot; message trailer.</p><p>The value is optional and defaults to the committer name and email. This option may be provided multiple times.</p> <p>--ack[=&lt;value&gt;]</p>
<p>Add &quot;Acked-by&quot; message trailer.</p><p>The value is optional and defaults to the committer’s name and email. This option may be provided multiple times.</p> <p>--review[=&lt;value&gt;]</p>
<p>Add &quot;Reviewed-by&quot; message trailer.</p><p>The value is optional and defaults to the committer’s name and email. This option may be provided multiple times.</p> <p>--author=&lt;name-and-email&gt;</p>
<p>Set the author &quot;name &lt;email&gt;&quot;</p>
<p>--authname=&lt;name&gt;</p>
<p>Set the author name</p>
<p>--authemail=&lt;email&gt;</p>
<p>Set the author email</p>
<p>--authdate=&lt;date&gt;</p>
<p>Set the date the patch was authored.</p><p>Use &quot;now&quot; to use the current time and date.</p> <p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
