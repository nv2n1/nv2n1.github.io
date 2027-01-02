---
title: "KiokuDB::Entry(3)"
name: "kiokudb-entry"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-entry/"
description: "KiokuDB::Entry – An entry in the database"
---

<p>KiokuDB::Entry – An entry in the database</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB::Entry-&gt;new(
        id =&gt; ...,
        data =&gt; ...
    );</code></pre><h2>DESCRIPTION</h2>
<p>This object provides the meta data for a single storage entry.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>The UUID for the entry. <p>If there is no ID then the entry is intrinsic.</p> </dd> 
<dt>root</dt> 
<dd>Whether or not this is a member of the root set (not subject to garbage collection, because storage was explicitly requested).</dd> 
<dt>data</dt> 
<dd>A simplified data structure modeling this object/reference. This is a tree, not a graph, and has no shared data (JSON compliant). All references are symbolic, using a KiokuDB::Reference object with UIDs as the address space.</dd> 
<dt>class</dt> 
<dd>If the entry is blessed, this contains the class of that object. <p>In the future this might be a complex structure for anonymous classes, e.g. the class and the runtime roles.</p> </dd> 
<dt>class_meta</dt> 
<dd>Optional information such as runtime roles to be applied to the object is stored in this hashref.</dd> 
<dt>tied</dt> 
<dd>One of &quot;HASH&quot;, &quot;ARRAY&quot;, &quot;SCALAR&quot; or &quot;GLOB&quot;. <p>&quot;data&quot; is assumed to be a reference or an intrinsic entry for the object driving the tied structure (e.g. the tied(%hash)).</p> </dd> 
<dt>prev</dt> 
<dd>Contains a link to a KiokuDB::Entry objects that precedes this one. <p>The last entry that was loaded from the store, or successfully written to the store for a given UUID is kept in the live object set.</p> <p>The collapser creates transient Entry objects, which if written to the store successfully replace the previous one.</p> </dd> 
<dt>backend_data</dt> 
<dd>Backends can use this to store additional meta data as they see fit. <p>For instance, this is used in the CouchDB backend to track entry revisions for the opportunistic locking, and in KiokuDB::Backend::BDB::GIN to to store extracted keys.</p> </dd> 
<dt>deleted</dt> 
<dd>Used for marking entries for deletion. <p>Deletion entries can be generated using the &quot;deletion_entry&quot; method, which creates a new derived entry with no data but retaining the ID.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
