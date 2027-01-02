---
title: "tdiary-setup(1)"
name: "tdiary-setup"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tdiary-setup/"
description: "tdiary-setup – installer to set up tdiary files for a user"
---

<p>tdiary-setup – installer to set up tdiary files for a user</p> <h2>SYNOPSIS</h2>
<pre><code>tdiary-setup [default | symlink | copy | update ] directory</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tdiary-setup</b> commands.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the <b>Info</b> files.</p>
<dl> 
<dt>default</dt> 
<dd>Copy CGI files and set up a tdiary user. Choose default if your httpd runs under suEXEC mode, which is generally recommended to make security stronger.</dd> 
<dt>symlink</dt> 
<dd>Make symbolic links and set up a tdiary user. Choose symlink if your httpd does not run under suEXEC mode.</dd> 
<dt>copy</dt> 
<dd>Copy all the files and set up a tdiary user.</dd> 
<dt>update</dt> 
<dd>Update existing tDiary setting. Use this when you update the tdiary package.</dd> 
<dt><i>directory</i></dt> 
<dd>Directory where CGI files will be copied. If the directory does not exist it will be made.</dd>
</dl> <h2>USAGE</h2>
<p><b>tdiary-setup</b> default /home/foo/public_html/diary</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Daigo Moriwaki beatles@sgtpepper.net for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL Version 2.</p>
