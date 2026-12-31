---

title: "stg-edit(1)"
name: "stg-edit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-edit/"
description: "stg-edit – Edit a patch"
---

<p>stg-edit – Edit a patch</p> <h2>SYNOPSIS</h2>
<pre><code>stg edit [OPTIONS] [patch]</code></pre><h2>DESCRIPTION</h2>
<p>Edit a patch. Various aspects of a patch may be edited, including the message, author, patch name, or even the patch’s diff.</p>
<p>By default, the topmost patch is edited.</p>
<p>With no options or when <i>--edit</i> is specified, the patch details are edited interactively. Alternatively, command line options may be used to modify the patch non-interactively.</p>
<p>The <i>--diff</i> option causes the patch’s diff to be appended to the patch description when editing interactively. This diff may be edited interactively (or just used as a reference when editing the patch’s message). The StGit attempts to apply the modified diff to the patch’s parent tree. If the updated diff does not apply, no changes are made to the patch and the edited patch is saved to a file which may be corrected and then fed-back into <b>stg edit --file</b>.</p> <h2>OPTIONS</h2>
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
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--save-template=&lt;file&gt;</p>
<p>Instead of running the command, just write the patch description to FILE, and exit. (If FILE is &quot;-&quot;, write to stdout.)</p><p>When driving StGit from another program, it may be useful to first call a command with <i>--save-template</i>, then let the user edit the message, and then call the same command with <i>--file</i>.</p> <p>-t &lt;treeish&gt;, --set-tree=&lt;treeish&gt;</p>
<p>Set the patch’s git tree to the specified treeish without changing the tree of any other patches. When used on the top patch, the index and work tree will be updated to match the new tree. This low-level option is primarily meant to be used by tools built on top of StGit, such as the Emacs mode. See also the <i>--set-tree</i> flag of <b><a href="/docs/linux/man/1-stg-push/">stg-push</a></b>(1).</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
