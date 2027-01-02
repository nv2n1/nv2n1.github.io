---
title: "Test::Data(3)"
name: "test-data"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-data/"
description: "Test::Data – test functions for particular variable types"
---

<p>Test::Data -- test functions for particular variable types</p> <h2>SYNOPSIS</h2>
<pre><code>use Test::Data qw(Scalar Array Hash Function);</code></pre><h2>DESCRIPTION</h2>
<p>Test::Data provides utility functions to check properties and values of data and variables.</p> <h3>Functions</h3>
<p>Plug-in modules define functions for each data type. See the appropriate module.</p> <h3>How it works</h3>
<p>The Test::Data module simply emports functions from Test::Data::* modules. Each module defines a self-contained function, and puts that function name into @EXPORT. Test::Data defines its own import function, but that does not matter to the plug-in modules.</p>
<p>If you want to write a plug-in module, follow the example of one that already exists. Name the module Test::Data::Foo, where you replace Foo with the right name. Test::Data should automatically find it.</p> <h2>BUGS</h2>
<p>I'm not a very good Windows Perler, so some things don't work as they should on Windows. I recently got a Windows box so I can test things, but if you run into problems, I can use all the patches or advice you care to send.</p> <h2>SEE ALSO</h2>
<p>Test::Data::Scalar, Test::Data::Array, Test::Data::Hash, Test::Data::Function, Test::Builder</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>        https://github.com/briandfoy/test-data
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
