---
title: "matchpathcon(8)"
name: "matchpathcon"
section: "8"
letter: "m"
url: "/docs/linux/man/8-matchpathcon/"
description: "matchpathcon – get the default SELinux security context for the specified path from the file contexts configuration"
---

<p>matchpathcon – get the default SELinux security context for the specified path from the file contexts configuration</p> <h2>SYNOPSIS</h2>
<pre><code>matchpathcon [-V] [-N] [-n] [-m type] [-f file_contexts_file] [-p prefix] [-P policy_root_path] filepath...</code></pre><h2>DESCRIPTION</h2>
<p><b>matchpathcon</b> queries the system policy and outputs the default security context associated with the filepath.</p>
<p><b>Note:</b> Identical paths can have different security contexts, depending on the file type (regular file, directory, link file, char file ...).</p>
<p><b>matchpathcon</b> will also take the file type into consideration in determining the default security context if the file exists. If the file does not exist, no file type matching will occur.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b><i> type</i></dt> 
<dd>Force file type for the lookup. Valid types are <b>file</b>, <b>dir</b>, <b>pipe</b>, <b>chr_file</b>, <b>blk_file</b>, <b>lnk_file</b>, <b>sock_file</b></dd> 
<dt><b>-n</b></dt> 
<dd>Do not display path</dd> 
<dt><b>-N</b></dt> 
<dd>Do not use translations</dd> 
<dt><b>-f</b><i> file_context_file</i></dt> 
<dd>Use alternate file_context file</dd> 
<dt><b>-p</b><i> prefix</i></dt> 
<dd>Use prefix to speed up translations</dd> 
<dt><b>-P</b><i> policy_root_path</i></dt> 
<dd>Use alternate policy root path</dd> 
<dt><b>-V</b></dt> 
<dd>Verify file context on disk matches defaults</dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show the default label of sock_file cups.sock
# matchpathcon -m sock_file /var/run/cups/cups.sock
Verify that /var/www/html directory is labeled correctly (the content of the folder is not checked)
# matchpathcon -V /var/www/html</pre> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-matchpathcon/">matchpathcon</a></b>(3)</p>
