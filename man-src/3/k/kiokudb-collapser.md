---
title: "KiokuDB::Collapser(3)"
name: "kiokudb-collapser"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-collapser/"
description: "KiokuDB::Collapser – Collapse object hierarchies to entry data"
---

<p>KiokuDB::Collapser – Collapse object hierarchies to entry data</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # mostly internal</code></pre><h2>DESCRIPTION</h2>
<p>The collapser simplifies real objects into KiokuDB::Entry objects to pass to the backend.</p>
<p>Non object data is collapsed by walking it with Data::Visitor (which KiokuDB::Collapser inherits from).</p>
<p>Object collapsing is detailed in &quot;COLLAPSING STRATEGIES&quot;.</p>
<p>The object's data will be copied into the KiokuDB::Entry with references to other data structures translated into KiokuDB::Reference objects.</p>
<p>Reference addresses are mapped to unique identifiers, which are generated as necessary.</p> <h3>Compacting</h3>
<p>If &quot;compact&quot; is disabled then every reference is symbolic, and every data structure has an entry.</p>
<p>If compacting is enabled (the default) the minimum number of entry objects required for consistency is created.</p>
<p>Every blessed, shared or tied data structure requires an entry object, as does every target of a weak reference. &quot;Simple&quot; structures, such as plain hashes/arrays will be left inline as data intrinsic to the object it was found in.</p>
<p>Compacting is usually desirable, but sometimes isn't (for instance with an RDF like store).</p> <h2>COLLAPSING STRATEGIES</h2>
<p>Collapsing strategies are chosen based on the type of the object being collapsed, using KiokuDB::TypeMap::Resolver.</p>
<p>The resolver consults the typemap (KiokuDB::TypeMap), and caches the results as keyed by &quot;ref $object&quot;.</p>
<p>The typemap contains normal entries (keyed by &quot;ref $object eq $class&quot;) or isa entries (filtered by &quot;$object-&gt;isa($class)&quot;). The rationale is that a typemap entry for a superclass might not support all subclasses as well.</p>
<p>Any strategy may be collapsed as a first class object, or intrinsically, inside its parent (in which case it isn't assigned a UUID). This is determined based on the &quot;intrinsic&quot; attribute to the entry. For instance, if Path::Class related objects should be collapsed as if they are values, the following typemap entry can be used:</p>

<pre>    isa_entries =&gt; {
        'Path::Class::Entity' =&gt; KiokuDB::TypeMap::Entry::Callback-&gt;new(
            intrinsic =&gt; 1,
            collapse  =&gt; &quot;stringify&quot;,
            expand    =&gt; &quot;new&quot;,
        ),
    },
</pre>
<p>If no typemap entry exists, KiokuDB::TypeMap::Entry::MOP is used by default. See KiokuDB::TypeMap::Resolver for more details.</p>
<p>These are the strategies in brief:</p> <h3>MOP</h3>
<p>When the object has a Class::MOP registered metaclass (any Moose object, but not only), the MOP is used to walk the object's attributes and construct the simplified version without breaking encapsulation.</p>
<p>See KiokuDB::TypeMap::Entry::MOP.</p> <h3>Naive</h3>
<p>This collapsing strategy simply walks the object's data using Data::Visitor.</p>
<p>This allows collapsing of Class::Accessor based objects, for instance, but should be used with care.</p>
<p>See KiokuDB::TypeMap::Entry::Naive</p> <h3>Callback</h3>
<p>This collapsing strategy allows callbacks to be used to map the types.</p>
<p>It is more limited than the other strategies, but very convenient for simple values.</p>
<p>See KiokuDB::TypeMap::Entry::Callback for more details.</p> <h3>Passthrough</h3>
<p>This delegates collapsing to the backend serialization. This is convenient for when a backend uses e.g. Storable to serialize entries, and the object in question already has a &quot;STORABLE_freeze&quot; and &quot;STORABLE_thaw&quot; method.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
