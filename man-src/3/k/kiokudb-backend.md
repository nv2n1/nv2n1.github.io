---
title: "KiokuDB::Backend(3)"
name: "kiokudb-backend"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend/"
description: "KiokuDB::Backend – Backend interface role"
---

<p>KiokuDB::Backend – Backend interface role</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::Backend::Foo;
    use Moose;
    # load the core api and additional interfaces based on backend capabilities
    with qw(
        KiokuDB::Backend
        KiokuDB::Backend::Role::TXN
        KiokuDB::Backend::Role::Clear
        KiokuDB::Backend::Role::Scan
        KiokuDB::Backend::Role::UnicodeSafe
        KiokuDB::Backend::Role::BinarySafe
    );
    sub insert { ... }
    sub get { ... }
    sub delete { ... }
    sub exists { ... }
    # use the backend like this:
    my $dir = KiokuDB-&gt;new(
        backend =&gt; KiokuDB::Backend::Foo-&gt;new( );
    );</code></pre><h2>DESCRIPTION</h2>
<p>KiokuDB is designed to be fairly backend agnostic.</p>
<p>This role defines the minimal API for writing new backends.</p> <h2>TRANSACTIONS</h2>
<p>This role is supplemented by KiokuDB::Backend::Role::TXN, a role for first class transaction support that issues rollbacks using the KiokuDB::Entry objects.</p> <h2>QUERYING</h2>
<p>This role is supplemented by KiokuDB::Backend::Role::Query, a role for backend specific queries.</p>
<p>KiokuDB::Backend::Role::Query::Simple provides a universal query api for backends that can perform property based lookup.</p>
<p>KiokuDB::Backend::Role::Query::GIN is a role for using Search::GIN based indexing/querying with backends that do not natively support querying.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>get @ids</dt> 
<dd>Retrieve the KiokuDB::Entry objects associated with the @ids. <p>If any other error is encountered, this method should die.</p> <p>The backend may store private data in &quot;backend_data&quot;, to be used in a subsequent update.</p> <p>Returns a list of KiokuDB::Entry, with the order corresponding to @ids. If an entry does not exist then &quot;undef&quot; should be returned in place of it. The backend may abort retrieval on the first non existent entry.</p> </dd> 
<dt>insert @entries</dt> 
<dd>Insert entries to the store. <p>If the backend is transactional this operation should be atomic with respect to the inserted/updated data.</p> <p>The backend is required to store the data in the fields &quot;data&quot;, &quot;class&quot; using the key in &quot;id&quot;.</p> <p>Entries which have an entry in &quot;prev&quot; denote updates (either objects that have been previously stored, or objects that were looked up). The previous entry may be used to compare state for issuing a partial update, and will contain the value of &quot;backend_data&quot; for any other state tracking.</p> <p>&quot;object&quot; is a weak reference to the object this entry is representing, and may be used for high level indexing. Do not use this field for storage.</p> <p>If this backend implements some form of garbage collection, &quot;root&quot; denotes that the objects is part of the root set.</p> <p>After all entries have been successfully written, &quot;backend_data&quot; should be set if necessary just as in &quot;get&quot;.</p> <p>Has no return value.</p> <p>If &quot;insert&quot; does not die the write is assumed to be successful.</p> </dd> 
<dt>delete @ids_or_entries</dt> 
<dd>Delete the specified IDs or entries. <p>If the user provided objects then entries will be passed in. Any associated state the entries may have (e.g. a revision) should be used in order to enforce atomicity with respect to the time when the objects were loaded.</p> <p>After all entries have been successfully deleted, &quot;deleted&quot; should be set. The entry passed in is the same one as was loaded by &quot;get&quot; or last written by &quot;insert&quot;, so it is already up to date in the live objects.</p> <p>Has no return value.</p> <p>If &quot;delete&quot; does not die the write is assumed to be successful.</p> </dd> 
<dt>exists @ids</dt> 
<dd>Check for existence of the specified IDs, without retrieving their data. <p>Returns a list of true or false values.</p> </dd>
</dl> <h2>METHODS</h2>
<p>These methods are provided by the KiokuDB::Backend role, and may be overridden.</p>
<dl> 
<dt>new_from_dsn</dt> 
<dd>Parses the second half of the DSN using &quot;parse_dsn_params&quot; and instantiates a new object using &quot;new_from_dsn&quot;. <p>See KiokuDB::Util.</p> </dd> 
<dt>new_from_dsn_params @args</dt> 
<dd>Takes DSN parameters and converts them to arguments suitable for &quot;new&quot;</dd> 
<dt>parse_dsn_params $str</dt> 
<dd>The string is split on &quot;;&quot; to produce arguments. Arguments in the form &quot;foo=bar&quot; are split on &quot;=&quot; into a key/value pair, and other arguments are treated as a boolean key and returned as &quot;$arg =&gt; 1&quot;.</dd>
</dl> <h2>ADDITIONAL INTERFACES</h2>
<p>Your backend may include more roles, based on its capabilities.</p>
<dl> 
<dt>KiokuDB::Backend::Serialize</dt> 
 
<dt>KiokuDB::Backend::Serialize::Delegate</dt> 
<dd>For the actual serialization of entries, there are a number of serialization roles.</dd> 
<dt>KiokuDB::Backend::Role::Clear</dt> 
<dd>API for clearing all entries.</dd> 
<dt>KiokuDB::Backend::Role::Scan</dt> 
<dd>API for enumerating entries.</dd> 
<dt>KiokuDB::Backend::Role::BinarySafe</dt> 
 
<dt>KiokuDB::Backend::Role::UnicodeSafe</dt> 
<dd>If your serialization is able to store arbitrary binary data and/or unicode strings, these informational roles should be included.</dd> 
<dt>KiokuDB::Backend::Role::TXN</dt> 
<dd>If your storage supports nested transactions (&quot;txn_begin&quot;, &quot;txn_commit&quot; etc) this role provides the api to expose that functionality to the high level KiokuDB api.</dd> 
<dt>KiokuDB::Backend::Role::Query</dt> 
 
<dt>KiokuDB::Backend::Role::Query::GIN</dt> 
<dd>If your backend supports querying of some sort, these are the roles to include. <p>The querying API uses backend specific lookups to fetch entries, which KiokuDB will then relink into result objects.</p> </dd>
</dl> <h2>SHARED BACKENDS</h2>
<p>A backend may be shared by several KiokuDB instances, each with its own distinct live object set. The backend may choose to share cached entry <b>data</b>, as that is not mutated by KiokuDB::Linker, but not the KiokuDB::Entry instances themselves.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
