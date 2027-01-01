---
title: "File::File::Rename::Unicode(3)"
name: "file-file-rename-unicode"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-file-rename-unicode/"
description: "File::Rename::Unicode – Unicode wrapper for user code for File::Rename"
---

<p>File::Rename::Unicode – Unicode wrapper for user code for File::Rename</p> <h2>SYNOPSIS</h2>
<pre><code>    require File::Rename::Unicode;
    my $sub = File::Rename::Unicode::code($code, $enc);</code></pre><h2>DESCRIPTION</h2> <h3>FUNCTIONS</h3>
<dl> 
<dt>code()</dt> 
<dd>Wrap the call to user code in utf8/unicode features.</dd>
</dl> <h3>OPTIONS</h3>
<p>See rename script --unicode option</p>
<p>See File::Rename for unicode_strings option</p> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>SEE ALSO</h2>
<p><b>File::Rename</b>(3), <b><a href="/docs/linux/man/1-rename/">rename</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Robin Barker &lt;RMBarker@cpan.org&gt;</p> <h2>DIAGNOSTICS</h2>
<p>None</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2021 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p>
