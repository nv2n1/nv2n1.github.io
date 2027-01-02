---
title: "File::Copy::Link(3)"
name: "file-copy-link"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-copy-link/"
description: "File::Copy::Link – extension for replacing a link by a copy of the linked file"
---

<p>File::Copy::Link – extension for replacing a link by a copy of the linked file</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Copy::Link;
  copylink 'file.lnk'; 
  use File::Copy::Link qw(safecopylink);
  safecopylink 'file.lnk';</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>&quot;copylink&quot;</dt> 
<dd>reads the filename linked to by the argument and replaced the link with a copy of the file. It opens a filehandle to read from the link, deletes the link, and then copies the filehandle back to the link.</dd> 
<dt>&quot;safecopylink&quot;</dt> 
<dd>does the same as &quot;copylink&quot; but without the open-and-delete manouvre. Instead, it uses &quot;File::Spec::Link&quot; to find the target of the link and copies from there.</dd>
</dl>
<p>This module is mostly a wrapper round &quot;File::Spec::Link::linked&quot; and &quot;File::Copy::copy&quot;, the functionality is available in a command line script <i>copylink</i>.</p> <h3>EXPORT</h3>
<p>Nothing by default, can export &quot;copylink&quot;, `&quot;safecopylink&quot;.</p> <h2>SEE ALSO</h2>
<p><b>copylink</b>(1) <b>File::Copy</b>(3) <b>File::Spec::Link</b>(3)</p> <h2>AUTHOR</h2>
<p>Robin Barker, &lt;RMBarker@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003, 2006, 2007, 2011, 2014, 2024 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
