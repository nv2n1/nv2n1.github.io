---

title: "stg-squash(1)"
name: "stg-squash"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-squash/"
description: "stg-squash – Squash two or more patches into one"
---

<p>stg-squash – Squash two or more patches into one</p> <h2>SYNOPSIS</h2>
<pre><code>stg squash [OPTIONS] &lt;patch&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Squash two or more patches, creating one patch with their combined changes.</p>
<p>The squash process, at a high level:</p>

<p>1.Pop all the given patches, plus any other patches on top of them.</p>

<p>2.Push the given patches in the order they were given on the command line. This establishes a tree containing the combined changes from the given patches.</p>

<p>3.Replace given patches with a new, squashed patch.</p>

<p>4.Allow the user to interactively edit the commit message of the new, squashed patch.</p>

<p>5.Push other patches that were popped in step (1), if any.</p>
<p>Conflicts can occur whenever a patch is pushed; this is, in steps (2) and (5). If conflicts occur, the squash command will halt such that the conflicts may be resolved manually.</p> <h2>OPTIONS</h2>
<p>-n &lt;name&gt;, --name=&lt;name&gt;</p>
<p>Use &lt;name&gt; for the squashed patch</p>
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
