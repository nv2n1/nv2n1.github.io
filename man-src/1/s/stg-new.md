---

title: "stg-new(1)"
name: "stg-new"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-new/"
description: "stg-new – Create a new patch at top of the stack"
---

<p>stg-new – Create a new patch at top of the stack</p> <h2>SYNOPSIS</h2>
<pre><code>stg new [OPTIONS] [patchname] [-- &lt;path&gt;...]
stg new [OPTIONS] [--name &lt;patchname&gt;] [-- &lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new, empty patch on the current stack. The new patch is created on top of the currently applied patches, and is made the new top of the stack. Uncommitted changes in the work tree are not included in the patch — that is handled by stg-refresh.</p>
<p>The given patch name must be unique in the stack. If no name is given, one is generated from the first line of the patch’s commit message.</p>
<p>Patch names follow the rules for Git references with the additional constraint that patch names may not contain the <i>/</i> character. See <b><a href="/docs/linux/man/1-git-check-ref-format/">git-check-ref-format</a></b>(1) for details.</p>
<p>Patch names may start with a leading <i>-</i>. When specifying such a patch name on the command line, the leading <i>-</i> may be escaped with a single backslash as in <i>\-patch-name</i> to disambiguate the patch name from command line options.</p>
<p>An editor will be launched to edit the commit message to be used for the patch, unless the <i>--message</i> flag already specified one. The <i>patchdescr.tmpl</i> template file (if available) is used to pre-fill the editor.</p> <h2>OPTIONS</h2>
<p>-n &lt;name&gt;, --name=&lt;name&gt;</p>
<p>Alternative to the [patchname] argument for specifying the name of the new patch. This option allows the patch name to start with an unescaped leading <i>-</i>.</p>
<p>-r, --refresh</p>
<p>Refresh the new patch with changes from work tree. New patches are empty by default, but with this option the new patch will capture outstanding changes in the work tree as if <b><a href="/docs/linux/man/1-stg-refresh/">stg-refresh</a></b>(1) was run. Use <i>--index</i> to refresh from the index instead of the work tree.</p>
<p>-i, --index</p>
<p>Instead of refreshing the patch with the current contents of the worktree, use the current contents of the index.</p>
<p>-F, --force</p>
<p>Force refresh with staged and unstaged changes.</p><p>By default, if there are staged changes in the index along with unstaged changes in the work tree, the command will abort. This option forces the command to proceed using both the staged and unstaged changes.</p> <p>--submodules</p>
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
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--save-template=&lt;file&gt;</p>
<p>Instead of running the command, just write the patch description to FILE, and exit. (If FILE is &quot;-&quot;, write to stdout.)</p><p>When driving StGit from another program, it may be useful to first call a command with <i>--save-template</i>, then let the user edit the message, and then call the same command with <i>--file</i>.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
