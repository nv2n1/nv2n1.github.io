---
title: "Specio::PartialDump(3)"
name: "specio-partialdump"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-partialdump/"
description: "Specio::PartialDump – A partially rear-ended copy of Devel::PartialDump without prereqs"
---

<p>Specio::PartialDump – A partially rear-ended copy of Devel::PartialDump without prereqs</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  use Specio::PartialDump qw( partial_dump );
  partial_dump( { foo =&gt; 42 } );
  partial_dump(qw( a b c d e f g ));
  partial_dump( foo =&gt; 42, bar =&gt; [ 1, 2, 3 ], );</code></pre><h2>DESCRIPTION</h2>
<p>This is a copy of Devel::PartialDump with all the OO bits and prereqs removed. You may want to use this module in your own code to generate nicely formatted messages when a type constraint fails.</p>
<p>This module optionally exports one sub, &quot;partial_dump&quot;. This sub accepts any number of arguments. If given more than one, it will assume that it's either been given a list of key/value pairs (to build a hash) or a list of values (to build an array) and dump them appropriately. Objects and references are stringified in a sane way.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
