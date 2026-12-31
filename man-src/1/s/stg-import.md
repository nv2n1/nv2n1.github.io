---

title: "stg-import(1)"
name: "stg-import"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-import/"
description: "stg-import – Import patches to stack"
---

<p>stg-import – Import patches to stack</p> <h2>SYNOPSIS</h2>
<pre><code>stg import [OPTIONS] &lt;diff-path&gt;
stg import [OPTIONS] -m [&lt;mail-path&gt;|&lt;Maildir-path&gt;]
stg import [OPTIONS] -M [&lt;mbox-path&gt;]
stg import [OPTIONS] -S [&lt;series-path&gt;]
stg import [OPTIONS] -u &lt;diff-url&gt;
stg import [OPTIONS] -u -m &lt;mail-url&gt;
stg import [OPTIONS] -u -M &lt;mbox-url&gt;
stg import [OPTIONS] -u -S &lt;series-url&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Import patches from various sources to the stack.</p>
<p>The simplest usage is to import a diff/patch file into the stack from a local file. By default, the file name is used as the patch name, but this can be overridden with <i>--name</i>. The patch can either be a normal file with the description at the top, or it can have standard mail format. The &quot;Subject&quot;, &quot;From&quot;, and &quot;Date&quot; headers will be used for the imported patch’s author details.</p>
<p>Patches may also be imported from a mail file (-m/--mail), an mbox (-M/--mbox), or a series (-S/--series). Furthermore, the -u/--url option allows the patches source to be fetched from a url instead of from a local file.</p>
<p>If a patch does not apply cleanly import is aborted unless <i>--reject</i> is specified, in which case it will apply to the work tree the parts of the patch that are applicable, leave the rejected hunks in corresponding *.rej files, and add an empty patch to the stack.</p>
<p>The patch description must be separated from the diff with a &quot;---&quot; line.</p> <h2>OPTIONS</h2>
<p>-m, --mail</p>
<p>Import patch from an email file</p>
<p>-M, --mbox</p>
<p>Import patch series from an mbox file</p>
<p>-S, --series</p>
<p>Import patch series from a series file are tar archive.</p>
<p>-u, --url</p>
<p>Retrieve source from a url instead of local file</p>
<p>-n &lt;name&gt;, --name=&lt;name&gt;</p>
<p>Use &lt;name&gt; as the patch name</p>
<p>-p &lt;n&gt;, --strip=&lt;n&gt;</p>
<p>Remove &lt;n&gt; leading components from diff paths (default 1)</p>
<p>--directory=&lt;root&gt;</p>
<p>Prepend &lt;root&gt; to all filenames. If a &quot;-p&quot; argument is also passed, it is applied before prepending the new root.</p>
<p>-t, --stripname</p>
<p>Strip number and extension from patch name</p>
<p>-C &lt;n&gt;</p>
<p>Ensure &lt;n&gt; lines of matching context for each change</p>
<p>-3, --3way</p>
<p>Attempt 3-way merge if the patch records the identity of blobs it is supposed to apply to and those blobs are available locally.</p>
<p>-i, --ignore</p>
<p>Ignore the applied patches in the series</p>
<p>--replace</p>
<p>Replace the unapplied patches in the series</p>
<p>-b &lt;committish&gt;, --base=&lt;committish&gt;</p>
<p>Use &lt;committish&gt; instead of HEAD for file importing</p>
<p>--reject</p>
<p>Leave rejected hunks in &quot;.rej&quot; files</p>
<p>--keep-cr</p>
<p>Do not remove &quot;\r&quot; from email lines ending with &quot;\r\n&quot;</p>
<p>--message-id</p>
<p>Create Message-ID trailer in patch description based on the Message-ID email header. This option is applicable when importing with <i>--mail</i> or <i>--mbox</i>. This behavior may also be enabled via the &quot;stgit.import.message-id&quot; configuration option.</p>
<p>-e, --edit</p>
<p>Invoke editor for patch description</p>
<p>-d, --diff</p>
<p>Show diff when editing patch description</p>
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
