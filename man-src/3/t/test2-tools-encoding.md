---
title: "Test2::Tools::Encoding(3)"
name: "test2-tools-encoding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-encoding/"
description: "Test2::Tools::Encoding – Tools for managing the encoding of Test2 based tests."
---

<p>Test2::Tools::Encoding – Tools for managing the encoding of Test2 based tests.</p> <h2>DESCRIPTION</h2>
<p>This module exports a function that lets you dynamically change the output encoding at will.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Encoding;
    set_encoding('utf8');</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>set_encoding($encoding)</dt> 
<dd>This will set the encoding to whatever you specify. This will only affect the output of the current formatter, which is usually your TAP output formatter.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
