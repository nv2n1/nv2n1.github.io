---
title: "KiokuDB::TypeMap::ClassBuilders(3)"
name: "kiokudb-typemap-classbuilders"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-classbuilders/"
description: "KiokuDB::TypeMap::ClassBuilders – A typemap for standard class builders"
---

<p>KiokuDB::TypeMap::ClassBuilders – A typemap for standard class builders</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::TypeMap::ClassBuilders;
    my $t = KiokuDB::TypeMap::ClassBuilders-&gt;new(
        exclude =&gt; [qw(object_tiny)],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This typemap provides entries for some standard class builders from the CPAN.</p>
<p>This class does the KiokuDB::TypeMap::Composite role and can have its sub maps excluded or overridden.</p> <h2>SUPPORTED MODULES</h2>
<dl> 
<dt>Class::Accessor</dt> 
 
<dt>Object::Tiny</dt> 
 
<dt>Object::InsideOut</dt> 

</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
