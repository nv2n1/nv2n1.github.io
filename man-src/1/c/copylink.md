---
title: "copylink(1)"
name: "copylink"
section: "1"
letter: "c"
url: "/docs/linux/man/1-copylink/"
description: "copylink – replace a link with a copy of the linked file"
---

<p>copylink – replace a link with a copy of the linked file</p> <h2>SYNOPSIS</h2>
<pre><code>copylink [link ...]</code></pre><h2>DESCRIPTION</h2>
<p>Each of the links on the command line is replaced by a copy of the file that the link points too, so the copy can be edited without changing the original.</p>
<p>The command is intended for modifying perl source files created by &quot;./Configure -Dmksymlinks&quot;.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show usage and these options</dd> 
<dt><b>-m</b>|<b>--man</b></dt> 
<dd>Show manual page</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>File::Copy::Link</b>(3)</p> <h2>AUTHOR</h2>
<p>Robin Barker, &lt;RMBarker@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003, 2006, 2011, 2024 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
