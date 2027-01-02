---
title: "KiokuDB(3)"
name: "kiokudb"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb/"
description: "KiokuDB – Object Graph storage engine"
---

<p>KiokuDB – Object Graph storage engine</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB;
    # use a DSN
    my $d = KiokuDB-&gt;connect( $dsn, %args );
    # or manually instantiate a backend
    my $d = KiokuDB-&gt;new(
        backend =&gt; KiokuDB::Backend::Files-&gt;new(
            dir        =&gt; "/tmp/foo",
            serializer =&gt; "yaml",
        ),
    );
    # create a scope object
    my $s = $d-&gt;new_scope;
    # takes a snapshot of $some_object
    my $uuid = $d-&gt;store($some_object);
    # or with a custom ID:
    $d-&gt;store( $id =&gt; $some_object ); # $id can be any string
    # retrieve by ID
    my $some_object = $d-&gt;lookup($uuid);
    # some backends (like DBI) support simple searches
    $d-&gt;search({ name =&gt; "foo" });
    # others use GIN queries (DBI supports both)
    $d-&gt;search($gin_query);</code></pre><h2>DESCRIPTION</h2>
<p>KiokuDB is a Moose based frontend to various data stores, somewhere in between Tangram and Pixie.</p>
<p>Its purpose is to provide persistence for &quot;regular&quot; objects with as little effort as possible, without sacrificing control over how persistence is actually done, especially for harder to serialize objects.</p>
<p>KiokuDB is also non-invasive: it does not use ties, &quot;AUTOLOAD&quot;, proxy objects, &quot;sv_magic&quot; or any other type of trickery.</p>
<p>Many features important for proper Perl space semantics are supported, including shared data, circular structures, weak references, tied structures, etc.</p>
<p>KiokuDB is meant to solve two related persistence problems:</p>
<dl> 
<dt>Transparent persistence</dt> 
<dd>Store arbitrary objects without changing their class definitions or worrying about schema details, and without needing to conform to the limitations of a relational model.</dd> 
<dt>Interoperability</dt> 
<dd>Persisting arbitrary objects in a way that is compatible with existing data/code (for example interoperating with another app using CouchDB with JSPON semantics).</dd>
</dl> <h2>TUTORIAL</h2>
<p>If you're new to KiokuDB check out KiokuDB::Tutorial.</p> <h2>FUNDAMENTAL CONCEPTS</h2>
<p>In order to use any persistence framework it is important to understand what it does and how it does it.</p>
<p>Systems like Tangram or DBIx::Class generally require explicit meta data and use a schema, which makes them fairly predictable.</p>
<p>When using transparent systems like KiokuDB or Pixie it is more important to understand what's going on behind the scenes in order to avoid surprises and limitations.</p>
<p>An architectural overview is available on the website: &lt;http://www.iinteractive.com/kiokudb/arch.html&gt;</p>
<p>The process is explained here and in the various component documentation in more detail.</p> <h3>Collapsing</h3>
<p>When an object is stored using KiokuDB it's collapsed into an KiokuDB::Entry.</p>
<p>An entry is a simplified representation of the object, allowing the data to be saved in formats as simple as JSON.</p>
<p>References to other objects are converted to symbolic references in the entry, so objects can be saved independently of each other.</p>
<p>The entries are given to the KiokuDB::Backend for actual storage.</p>
<p>Collapsing is explained in detail in KiokuDB::Collapser. The way an entry is created varies with the object's class.</p> <h3>Linking</h3>
<p>When objects are loaded, entries are retrieved from the backend using their UIDs.</p>
<p>When a UID is already loaded (in the live object set of a KiokuDB instance, see KiokuDB::LiveObjects) the live object is used. This way references to shared objects are shared in memory regardless of the order the objects were stored or loaded.</p>
<p>This process is explained in detail in KiokuDB::Linker.</p> <h2>ROOT SET MEMBERSHIP</h2>
<p>Any object that is passed to &quot;store&quot; or &quot;insert&quot; directly is implicitly considered a member of the root set.</p>
<p>This flag implies that the object is an identified resource and should not be garbage collected with any of the proposed garbage collection schemes.</p>
<p>The root flag may be modified explicitly:</p>

<pre>    $kiokudb-&gt;set_root(@objects); # or unset_root
    $kiokudb-&gt;update(@objects);
</pre>
<p>Lastly, root set membership may also be specified explicitly by the typemap.</p>
<p>A root set member must be explicitly removed using &quot;delete&quot; or by removing it from the root set. Only non-members of the root set will be purged with any garbage collection scheme.</p> <h2>TRANSACTIONS</h2>
<p>On supporting backends the &quot;txn_do&quot; method will execute a block and commit the transaction at its end.</p>
<p>Nesting of &quot;txn_do&quot; blocks is always supported, though rolling back a nested transaction may produce different results on different backends.</p>
<p>If the backend does not support transactions &quot;txn_do&quot; simply executes the code block normally.</p> <h2>CONCURRENCY</h2>
<p>Most transactional backends are also concurrent.</p>
<p>KiokuDB::Backend::BDB and KiokuDB::Backend::CouchDB default to serializable transaction isolation and do not suffer from deadlocks, but serialization errors may occur, aborting the transaction (in which case the transaction should be tried again).</p>
<p>KiokuDB::Backend::Files provides good concurrency support but will only detect deadlocks on platforms which return &quot;EDEADLK&quot; from &quot;flock&quot;. Directory::Transactional may provide alternative mechanisms in the future.</p>
<p>Concurrency support in KiokuDB::Backend::DBI depends on the database. SQLite defaults to serializable transaction isolation out of the box, whereas MySQL and PostgreSQL default to read committed.</p>
<p>Depending on your application read committed isolation may be sufficient, but due to the graph structure nature of the data repeatable reads or serializable level isolation is highly recommended. Read committed isolation generally works well when each row in the database is more or less independent of others, and various constraints ensure integrity. Unfortunately this is not the case with the graph layout.</p>
<p>To enable stronger isolation guarantees see &quot;Transactions&quot; in KiokuDB::Backend::DBI for per-database pointers.</p> <h2>ATTRIBUTES</h2>
<p>KiokuDB uses a number of delegates which do the actual work.</p>
<p>Of these only &quot;backend&quot; is required, the rest have default definitions.</p>
<p>Additional attributes that are not commonly used are listed in &quot;INTERNAL ATTRIBUTES&quot;.</p>
<dl> 
<dt>backend</dt> 
<dd>This attribute is required. <p>This must be an object that does KiokuDB::Backend.</p> <p>The backend handles storage and retrieval of entries.</p> </dd> 
<dt>typemap</dt> 
<dd>This is an instance KiokuDB::TypeMap. <p>The typemap contains entries which control how KiokuDB::Collapser and KiokuDB::Linker handle different types of objects.</p> </dd> 
<dt>allow_classes</dt> 
<dd>An array references of extra classes to allow. <p>Objects blessed into these classes will be collapsed using KiokuDB::TypeMap::Entry::Naive.</p> </dd> 
<dt>allow_bases</dt> 
<dd>An array references of extra base classes to allow. <p>Objects derived from these classes will be collapsed using KiokuDB::TypeMap::Entry::Naive.</p> </dd> 
<dt>allow_class_builders</dt> 
<dd>If true adds KiokuDB::TypeMap::ClassBuilders to the merged typemap. <p>It's possible to provide a hash reference of options to give to &quot;new&quot; in KiokuDB::TypeMap::ClassBuilders.</p> </dd> 
<dt>check_class_versions</dt> 
<dd>Controls whether or not the class versions of objects are checked on load. <p>Defaults to true.</p> </dd> 
<dt>class_version_table</dt> 
<dd>A table of classes and versions that is passed to the default typemap entry for Moose/Class::MOP objects. <p>When a class version has changed between the time that an object was stored and the time it's being retrieved, the data must be converted.</p> <p>See KiokuDB::TypeMap::Entry::MOP for more details.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>connect $dsn, %args</dt> 
<dd>DWIM wrapper for &quot;new&quot;. <p>$dsn represents some sort of backend (much like DBI dsns map to DBDs).</p> <p>An example DSN is:</p>  <pre>    my $dir = KiokuDB-&gt;connect(&quot;bdb:dir=path/to/data/&quot;);
    </pre> <p>The backend moniker name is extracted by splitting on the colon. The rest of the string is passed to &quot;new_from_dsn&quot;, which is documented in more detail in KiokuDB::Backend.</p> <p>Typically DSN arguments are separated by &quot;;&quot;, with &quot;=&quot; separating keys and values. Arguments with no value are assumed to denote boolean truth (e.g. &quot;jspon:dir=foo;pretty&quot; means &quot;dir =&gt; &quot;foo&quot;, pretty =&gt; 1&quot;). However, a backend may override the default parsing, so this is not guaranteed.</p> <p>Extra arguments are passed both to the backend constructor, and the &quot;KiokuDB&quot; constructor.</p> <p>Note that if you need a typemap you still need to pass it in:</p>  <pre>    KiokuDB-&gt;connect( $dsn, typemap =&gt; $typemap );
    </pre> <p>The DSN can also be a valid JSON string taking one of the following forms:</p>  <pre>    dsn =&gt; '[&quot;dbi:SQLite:foo&quot;,{&quot;schema&quot;:&quot;MyApp::DB&quot;}]'
    dsn =&gt; '{&quot;dsn&quot;:&quot;dbi:SQLite:foo&quot;,&quot;schema&quot;:&quot;MyApp::DB&quot;}'
    </pre> <p>This allows more complicated arguments to be specified accurately, or arbitrary options to be specified when the backend has nonstandard DSN parsing (for instance KiokuDB::Backend::DBI simply passes the string to DBI, so this is necessary in order to specify options on the command line).</p> </dd> 
<dt>configure $config_file, %args</dt> 
<dd>TODO</dd> 
<dt>new %args</dt> 
<dd>Creates a new directory object. <p>See &quot;ATTRIBUTES&quot;</p> </dd> 
<dt>new_scope</dt> 
<dd>Creates a new object scope. Handled by &quot;live_objects&quot;. <p>The object scope artificially bumps up the reference count of objects to ensure that they live at least as long as the scope does.</p> <p>This ensures that weak references aren't deleted prematurely, and the object graph doesn't get corrupted without needing to create circular structures and cleaning up leaks manually.</p> </dd> 
<dt>lookup @ids</dt> 
<dd>Fetches the objects for the specified IDs from the live object set or from storage.</dd> 
<dt>store @objects</dt> 
 
<dt>store %objects</dt> 
 
<dt>store_nonroot @objects</dt> 
 
<dt>store_nonroot %objects</dt> 
<dd>Recursively collapses @objects and inserts or updates the entries. <p>This performs a full update of every reachable object from @objects, snapshotting everything.</p> <p>Strings found in the object list are assumed to be IDs for the following objects.</p> <p>The &quot;nonroot&quot; variant will not mark the objects as members of the root set (therefore they will be subject to garbage collection).</p> </dd> 
<dt>update @objects</dt> 
<dd>Performs a shallow update of @objects (referents are not updated). <p>It is an error to update an object not in the database.</p> </dd> 
<dt>deep_update @objects</dt> 
<dd>Update @objects and all of the objects they reference. All references objects must already be in the database.</dd> 
<dt>insert @objects</dt> 
 
<dt>insert %objects</dt> 
 
<dt>insert_nonroot @objects</dt> 
 
<dt>insert_nonroot %objects</dt> 
<dd>Inserts objects to the database. <p>It is an error to insert objects that are already in the database, all elements of @objects must be new, but their referents don't have to be.</p> <p>@objects will be collapsed recursively, but the collapsing stops at known objects, which will not be updated.</p> <p>The &quot;nonroot&quot; variant will not mark the objects as members of the root set (therefore they will be subject to garbage collection).</p> </dd> 
<dt>delete @objects_or_ids</dt> 
<dd>Deletes the specified objects from the store. <p>Note that this can cause lookup errors if the object you are deleting is referred to by another object, because that link will be broken.</p> </dd> 
<dt>set_root @objects</dt> 
 
<dt>unset_root @objects</dt> 
<dd>Modify the &quot;root&quot; flag on the associated entries. <p>&quot;update&quot; must be called for the change to take effect.</p> </dd> 
<dt>txn_do $code, %args</dt> 
 
<dt>txn_do %args</dt> 
 
<dt>scoped_txn $code</dt> 
<dd>Executes $code within the scope of a transaction. <p>This requires that the backend supports transactions (KiokuDB::Backend::Role::TXN).</p> <p>If the backend does not support transactions, the code block will simply be invoked.</p> <p>Transactions may be nested.</p> <p>If the &quot;scope&quot; argument is true an implicit call to &quot;new_scope&quot; will be made, keeping the scope for the duration of the transaction.</p> <p>The return value is propagated from the code block, with handling of list/scalar/void context.</p> <p>&quot;scoped_txn&quot; is like &quot;txn_do&quot; but sets &quot;scope&quot; to true.</p> </dd> 
<dt>txn_begin</dt> 
 
<dt>txn_commit</dt> 
 
<dt>txn_rollback</dt> 
<dd>These methods simply call the corresponding methods on the backend. <p>Like &quot;txn_do&quot; these methods are no-ops if the backend does not support transactions.</p> </dd> 
<dt>search \%proto</dt> 
 
<dt>search @args</dt> 
<dd>Searching requires a backend that supports querying. <p>The &quot;\%proto&quot; form is currently unspecified but in the future should provide a simple but consistent way of looking up objects by attributes.</p> <p>The second form is backend specific querying, for instance Search::GIN::Query objects passed to KiokuDB::Backend::BDB::GIN or the generic GIN backend wrapper KiokuDB::GIN.</p> <p>Returns a Data::Stream::Bulk of the results.</p> </dd> 
<dt>root_set</dt> 
<dd>Returns a Data::Stream::Bulk of all the root objects in the database.</dd> 
<dt>all_objects</dt> 
<dd>Returns a Data::Stream::Bulk of all the objects in the database.</dd> 
<dt>grep $filter</dt> 
<dd>Returns a Data::Stream::Bulk of the objects in &quot;root_set&quot; filtered by $filter.</dd> 
<dt>scan $callback</dt> 
<dd>Iterates the root set calling $callback for each object.</dd> 
<dt>object_to_id</dt> 
 
<dt>objects_to_ids</dt> 
 
<dt>id_to_object</dt> 
 
<dt>ids_to_objects</dt> 
<dd>Delegates to KiokuDB::LiveObjects</dd> 
<dt>directory</dt> 
<dd>Returns $self. <p>This is used when setting up KiokuDB::Role::API delegation chains. Calling &quot;directory&quot; on any level of delegator will always return the real KiokuDB instance no matter how deep.</p> </dd>
</dl> <h2>GLOBALS</h2>
<dl> 
<dt>$SERIAL_IDS</dt> 
<dd>If set at compile time, the default UUID generation role will use serial IDs, instead of UUIDs. <p>This is useful for testing, since the same IDs will be issued each run, but is utterly broken in the face of concurrency.</p> </dd>
</dl> <h2>INTERNAL ATTRIBUTES</h2>
<p>These attributes are documented for completeness and should typically not be needed.</p>
<dl> 
<dt>collapser</dt> 
<dd>KiokuDB::Collapser <p>The collapser prepares objects for storage, by creating KiokuDB::Entry objects to pass to the backend.</p> </dd> 
<dt>linker</dt> 
<dd>KiokuDB::Linker <p>The linker links entries into functioning instances, loading necessary dependencies from the backend.</p> </dd> 
<dt>live_objects</dt> 
<dd>KiokuDB::LiveObjects <p>The live object set keeps track of objects and entries for the linker and the resolver.</p> <p>It also creates scope objects that help ensure objects don't garbage collect too early (&quot;new_scope&quot; in KiokuDB::LiveObjects, KiokuDB::LiveObjects::Scope), and transaction scope objects used by &quot;txn_do&quot; (KiokuDB::LiveObjects::TXNScope).</p> </dd> 
<dt>typemap_resolver</dt> 
<dd>An instance of KiokuDB::TypeMap::Resolver. Handles actual lookup and compilation of typemap entries, using the user typemap.</dd>
</dl> <h2>SEE ALSO</h2> <h3>Prior Art on the CPAN</h3>
<dl> 
<dt>Pixie</dt> 
 
<dt>DBM::Deep</dt> 
 
<dt>OOPS</dt> 
 
<dt>Tangram</dt> 
 
<dt>DBIx::Class</dt> 
<dd>Polymorphic retrieval is possible with DBIx::Class::DynamicSubclass</dd> 
<dt>Fey::ORM</dt> 
 
<dt>MooseX::Storage</dt> 

</dl> <h2>VERSION CONTROL</h2>
<p>KiokuDB is maintained using Git. Information about the repository is available on &lt;http://www.iinteractive.com/kiokudb/&gt;</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
