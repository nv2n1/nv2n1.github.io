---
title: "KiokuDB::TypeMap::Entry::Callback(3)"
name: "kiokudb-typemap-entry-callback"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-callback/"
description: "KiokuDB::TypeMap::Entry::Callback – Callback based inflation/deflation of objects"
---

<p>KiokuDB::TypeMap::Entry::Callback – Callback based inflation/deflation of objects</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB::TypeMap-&gt;new(
        entries =&gt; {
            'My::Class' =&gt; KiokuDB::TypeMap::Entry::Callback-&gt;new(
                expand =&gt; "new", # My::Class-&gt;new(%$self)
                collapse =&gt; sub {
                    my $self = shift;
                    return %$self; # provide args to 'new' in this example
                },
                id =&gt; sub { "foo" }, # 'id' callback is optional
            ),
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This KiokuDB::TypeMap entry provides callback based inflation/deflation.</p>
<p>The major limitation of this method is that it cannot be used for self referential structures. This is because the object being inflated is only constructed after all of its arguments are.</p>
<p>For the overwhelming majority of the use cases this is good enough though.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>collapse</dt> 
<dd>A method name or code reference invoked on the object during collapsing. <p>This is evaluated in list context, and the list of values it returns will be collapsed by the KiokuDB::Collapser and then stored.</p> </dd> 
<dt>expand</dt> 
<dd>A method name or code reference invoked on the class of the object during loading. <p>The arguments are as returned by the &quot;collapse&quot; callback.</p> </dd> 
<dt>id</dt> 
<dd>An optional method name or code reference invoked to get an ID for the object. <p>If one is not provided the default (UUID based) generation is used.</p> </dd> 
<dt>intrinsic</dt> 
<dd>A boolean denoting whether or not the object should be collapsed with no ID, and serialized as part of its parent object. <p>This is useful for value like objects, for whom the reference address makes no difference (such as URI objects).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
