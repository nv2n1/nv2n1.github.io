---
title: "Rose::Object(3)"
name: "rose-object"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-object/"
description: "Rose::Object – A simple object base class."
---

<p>Rose::Object – A simple object base class.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyObject;
    use Rose::Object;
    our @ISA = qw(Rose::Object);
    sub foo { ... }
    sub bar { ... }
    ...
    my $o = MyObject-&gt;new(foo =&gt; 'abc', bar =&gt; 5);
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Object is a generic object base class. It provides very little functionality, but a healthy dose of convention.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new, empty, hash-based object based on PARAMS, where PARAMS are name/value pairs, and then calls init (see below), passing PARAMS to it unmodified.</dd> 
<dt><b>init PARAMS</b></dt> 
<dd>Given a list of name/value pairs in PARAMS, calls the object method of each name, passing the corresponding value as an argument. The methods are called in the order that they appear in PARAMS. For example:  <pre>    $o-&gt;init(foo =&gt; 1, bar =&gt; 2);
    </pre> <p>is equivalent to the sequence:</p>  <pre>    $o-&gt;foo(1);
    $o-&gt;bar(2);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
