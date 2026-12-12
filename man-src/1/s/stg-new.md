---

title: "stg-new(1)"
name: "stg-new"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-new/"
description: "stg-new – Create a new, empty patch"
---

<p> stg-new &#8211; Create a new, empty patch </p>
<h2>SYNOPSIS</h2>
<pre><code>
stg new[options][--][&lt;name&gt;]
</code></pre>
<h2>DESCRIPTION</h2>
<p> Create a new, empty patch on the current stack. The new patch is created on top of the currently applied patches, and is made the new top of the stack. Uncommitted changes in the work tree are not included in the patch &#8212; that is handled by <code><a href="/docs/linux/man/1-stg-refresh/">stg-refresh</a></code>(1). </p>
<p> The given name must be unique in the stack, and may only contain alphanumeric characters, dashes and underscores. If no name is given, one is generated from the first line of the patch&#8217;s commit message. </p>
<p> An editor will be launched to edit the commit message to be used for the patch, unless the <i>--message</i> flag already specified one. The <i>patchdescr.tmpl</i> template file (if available) is used to pre-fill the editor.</p>
<h2>OPTIONS</h2>
<p> --author &quot;NAME &lt;EMAIL&gt;&quot;</p>
<dl>
<dd> Set the author details.</dd></dl>
<p> --authname NAME</p>
<dl>
<dd> Set the author name.</dd></dl>
<p> --authemail EMAIL</p>
<dl>
<dd> Set the author email.</dd></dl>
<p> --authdate DATE</p>
<dl>
<dd> Set the author date.</dd></dl>
<p> -m MESSAGE, --message MESSAGE</p>
<dl>
<dd> Use MESSAGE instead of invoking the editor.</dd></dl>
<p> -f FILE, --file FILE</p>
<dl>
<dd> Use the contents of FILE instead of invoking the editor. (If FILE is &quot;-&quot;, write to stdout.)</dd></dl>
<p> --save-template FILE</p>
<dl>
<dd> Instead of running the command, just write the message template to FILE, and exit. (If FILE is &quot;-&quot;, write to stdout.) </dd>
<p> When driving StGit from another program, it is often useful to first call a command with <i>--save-template</i>, then let the user edit the message, and then call the same command with <i>--file</i>.</dl>
<p> --sign</p>
<dl>
<dd> Add a &quot;Signed-off-by:&quot; to the end of the patch.</dd></dl>
<p> --ack</p>
<dl>
<dd> Add an &quot;Acked-by:&quot; line to the end of the patch.</dd></dl>
<h2>STGIT</h2>
<p> Part of the StGit suite &#8211; see <code><a href="/docs/linux/man/1-stg/">stg</a></code>(1) </p>
