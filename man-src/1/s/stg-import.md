---

title: "stg-import(1)"
name: "stg-import"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-import/"
description: "stg-import – Import a GNU diff file as a new patch"
---

<p> stg-import &#8211; Import a GNU diff file as a new patch </p>
<h2>SYNOPSIS</h2>
<pre><code>
stg import[options][--][&lt;file&gt; | &lt;url&gt;]
</code></pre>
<h2>DESCRIPTION</h2>
<p> Create a new patch and apply the given GNU diff file (or the standard input). By default, the file name is used as the patch name but this can be overridden with the <i>--name</i> option. The patch can either be a normal file with the description at the top or it can have standard mail format, the Subject, From and Date headers being used for generating the patch information. The command can also read series and mbox files. </p>
<p> If a patch does not apply cleanly, the failed diff is written to the .stgit-failed.patch file and an empty StGIT patch is added to the stack. </p>
<p> The patch description has to be separated from the data with a <i>&#8212;</i> line.</p>
<h2>OPTIONS</h2>
<p> -m, --mail</p>
<dl>
<dd> Import the patch from a standard e-mail file.</dd></dl>
<p> -M, --mbox</p>
<dl>
<dd> Import a series of patches from an mbox file.</dd></dl>
<p> -s, --series</p>
<dl>
<dd> Import a series of patches from a series file or a tar archive.</dd></dl>
<p> -u, --url</p>
<dl>
<dd> Import a patch from a URL.</dd></dl>
<p> -n NAME, --name NAME</p>
<dl>
<dd> Use NAME as the patch name.</dd></dl>
<p> -p N, --strip N</p>
<dl>
<dd> Remove N leading slashes from diff paths (default 1).</dd></dl>
<p> -t, --stripname</p>
<dl>
<dd> Strip numbering and extension from patch name.</dd></dl>
<p> -i, --ignore</p>
<dl>
<dd> Ignore the applied patches in the series.</dd></dl>
<p> --replace</p>
<dl>
<dd> Replace the unapplied patches in the series.</dd></dl>
<p> -b BASE, --base BASE</p>
<dl>
<dd> Use BASE instead of HEAD for file importing.</dd></dl>
<p> --reject</p>
<dl>
<dd> Leave the rejected hunks in corresponding *.rej files.</dd></dl>
<p> -e, --edit</p>
<dl>
<dd> Invoke an editor for the patch description.</dd></dl>
<p> -d, --showdiff</p>
<dl>
<dd> Show the patch content in the editor buffer.</dd></dl>
<p> -a &quot;NAME &lt;EMAIL&gt;&quot;, --author &quot;NAME &lt;EMAIL&gt;&quot;</p>
<dl>
<dd> Use &quot;NAME &lt;EMAIL&gt;&quot; as the author details.</dd></dl>
<p> --authname AUTHNAME</p>
<dl>
<dd> Use AUTHNAME as the author name.</dd></dl>
<p> --authemail AUTHEMAIL</p>
<dl>
<dd> Use AUTHEMAIL as the author e-mail.</dd></dl>
<p> --authdate AUTHDATE</p>
<dl>
<dd> Use AUTHDATE as the author date.</dd></dl>
<p> --sign</p>
<dl>
<dd> Add a &quot;Signed-off-by:&quot; to the end of the patch.</dd></dl>
<p> --ack</p>
<dl>
<dd> Add an &quot;Acked-by:&quot; line to the end of the patch.</dd></dl>
<h2>STGIT</h2>
<p> Part of the StGit suite &#8211; see <code><a href="/docs/linux/man/1-stg/">stg</a></code>(1) </p>
