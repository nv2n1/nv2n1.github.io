---
title: "gcli-attachments(1)"
name: "gcli-attachments"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-attachments/"
description: "gcli attachments – Create, view or update Bugzilla attachments"
---

<p><code>gcli attachments</code> – Create, view or update Bugzilla attachments</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli attachments</code></td> <td><code>-i</code> <var>attachment</var> <var>actions...</var></td> </tr>
</table><table> <tr> <td><code>gcli attachments</code></td> <td><code>create</code> <code>-f</code> <var>file</var> <code>-s</code> <var>summary</var> <code>-i</code> <var>bug-id</var> [<code>-p</code>] [<code>-P</code>] [<code>-c</code> <var>comment</var>] [fl C <var>content-type</var>] [<code>-F</code> <var>filename</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli attachments</code> is used to manage Bugzilla attachments. Attachments are referred to by unique IDs. You can assoiate attachments with one or more bugs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code>, <code>--id</code></dt> 
<dd>Execute actions on the given attachment ID.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Create an attachment. <p>The following flags can be specified:</p> <dl> 
<dt><code>-s</code>, <code>--summary</code> <var>summary</var></dt> 
<dd>Summary of the attachment</dd> 
<dt><code>-f</code>, <code>--file</code> <var>path</var></dt> 
<dd>Upload the given file as the attachment content. You can also use “-” to read the content from stdin.</dd> 
<dt><code>-i</code>, <code>--id</code> <var>bug-id</var></dt> 
<dd>Upload the attachment for the given <var>bug-id</var>.</dd> 
<dt><code>-F</code>, <code>--filename</code> <var>filename</var></dt> 
<dd>When uploading the file, <code>gcli attachments</code> uses the the filename from <code>-f</code> to pass the filename to Bugzilla. <code>-F</code> lets you pass a different file name and override the <code>-f</code> provided name. This is useful when reading the content from stdin.</dd> 
<dt><code>-c</code>, <code>--comment</code> <var>comment</var></dt> 
<dd>Comment for the attachment.</dd> 
<dt><code>-C</code>, <code>--content-type</code> <var>content-type</var></dt> 
<dd>Content type of the attachment. This option is set automatically when <code>-p</code> is set. Otherwise this option is mandatory.</dd> 
<dt><code>-p</code>, <code>--patch</code></dt> 
<dd>The attachment is a patch. When this flag is set you don't need to specify a content-type via <code>-C</code>.</dd> 
<dt><code>-P</code>, <code>--private</code></dt> 
<dd>The attachment is private.</dd> </dl> </dd>
</dl> <h2>ACTIONS</h2>
<p><var>actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>obsolete</code></dt> 
<dd>Mark the attachment as obsolete.</dd> 
<dt><code>get</code> [<code>-o</code> <var>output</var>]</dt> 
<dd>Print or download the attachment content. When <code>-o</code> is specified, the contents are written to the given file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print the content of attachment with ID 42:</p> <pre>$ gcli att -i 42 get</pre> <p>Create an attachment for bug 22 from a git diff:</p> <pre>$ git diff | gcli att create -f - -F gcli.diff -i 22 -s 'git diff' -p</pre> <p>Mark attachment 100 as obsolete:</p> <pre>$ gcli att -i 100 obsolete</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1),</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>There are a lot of features missing in this subcommand.</p>
