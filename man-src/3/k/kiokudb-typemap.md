---
title: "KiokuDB::TypeMap(3)"
name: "kiokudb-typemap"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap/"
description: "KiokuDB::TypeMap – Class to collapsing/expanding logic."
---

<p>KiokuDB::TypeMap – Class to collapsing/expanding logic.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::TypeMap;
    KiokuDB::TypeMap-&gt;new(
        entries =&gt; {
            'Foo' =&gt; KiokuDB::TypeMap::Entry::Naive-&gt;new,
        },
        isa_entries =&gt; {
            'My::Class' =&gt; KiokuDB::TypeMap::Entry::Naive-&gt;new,
        },
        includes =&gt; [
            $typemap_foo,
            $typemap_bar,
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>The KiokuDB typemap maps classes to KiokuDB::TypeMap::Entry objects.</p>
<p>The mapping is by class, and entries can be keyed normally (using &quot;ref $object&quot; equality) or by filtering on &quot;$object-&gt;isa($class)&quot; (&quot;isa_entries&quot;).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>entries</dt> 
<dd>A hash of normal entries.</dd> 
<dt>isa_entries</dt> 
<dd>A hash of &quot;$object-&gt;isa&quot; based entries.</dd> 
<dt>includes</dt> 
<dd>A list of parent typemaps to inherit entries from.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>resolve $class</dt> 
<dd>Given a class returns the &quot;KiokuDB::TypeMap::Entry&quot; object corresponding to that class. <p>Called by KiokuDB::TypeMap::Resolver</p> </dd> 
<dt>resolve_entry $entry</dt> 
<dd>If the entry is an alias, it will be resolved recursively, and simply returned otherwise.</dd> 
<dt>all_entries</dt> 
<dd>Returns the merged &quot;entries&quot; from this typemap and all the included typemaps.</dd> 
<dt>all_isa_entries</dt> 
<dd>Returns the merged &quot;isa_entries&quot; from this typemap and all the included typemaps.</dd> 
<dt>all_isa_entry_classes</dt> 
<dd>An array reference of all the classes in &quot;all_isa_entries&quot;, sorted from least derived to most derived.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
