---
title: "git-rename-file(1)"
name: "git-rename-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rename-file/"
description: "git-rename-file – Rename a file or directory and ensure Git recognizes the change, regardless of filesystem case-sensitivity."
---

<p><b>git-rename-file</b> - Rename a file or directory and ensure Git recognizes the change, regardless of filesystem case-sensitivity.</p> <h2>SYNOPSIS</h2>
<pre><code>git-rename-file OPTIONS source destination</code></pre><h2>DESCRIPTION</h2>
<p>The <b>git-rename-file</b> command renames a file or directory and ensures Git recognizes the change, regardless of filesystem case-sensitivity. It combines the functionality of the <b>mv</b> command and <b>git mv</b>.</p>
<p>This is particularly useful for renaming files or directories to change only their case, which might not be detected by Git on case-insensitive filesystems.</p> <h2>OPTIONS</h2>
<p>-h, --help Show usage information.</p> <h2>EXAMPLES</h2>
<p>Rename a file:</p>
<dl> 
 
<dd> <pre>git-rename-file old_filename new_filename</pre> </dd> 
 

</dl>
<p>Rename a directory:</p>
<dl> 
 
<dd> <pre>git-rename-file old_directory new_directory</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Zachary Miller &lt;<i>codebyzach@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p><i>https://github.com/tj/git-extras/issues</i></p> <h2>SEE ALSO</h2>
<p><i>https://github.com/tj/git-extras</i></p>
