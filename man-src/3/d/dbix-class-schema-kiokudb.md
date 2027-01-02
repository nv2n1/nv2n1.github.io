---
title: "DBIx::Class::Schema::KiokuDB(3)"
name: "dbix-class-schema-kiokudb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-kiokudb/"
description: "DBIx::Class::Schema::KiokuDB – Hybrid KiokuDB/DBIx::Class::Schema schema support."
---

<p>DBIx::Class::Schema::KiokuDB – Hybrid KiokuDB/DBIx::Class::Schema schema support.</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>SYNOPSIS</h2>
<p>Load this component into the schema:</p><pre><code>    package MyApp::DB;
    use base qw(DBIx::Class::Schema);
    __PACKAGE__-&gt;load_components(qw(Schema::KiokuDB));
    __PAKCAGE__-&gt;load_namespaces;</code></pre><p>Then load the DBIx::Class::KiokuDB component into every table that wants to refer to arbitrary KiokuDB objects:</p><pre><code>    package MyApp::DB::Result::Album;
    use base qw(DBIx::Class::Core);
    __PACKAGE__-&gt;load_components(qw(KiokuDB));
    __PACKAGE__-&gt;table('album');
    __PACKAGE__-&gt;add_columns(
        id =&gt; { data_type =&gt; "integer" },
        title =&gt; { data_type =&gt; "varchar" },
        # the foreign key for the KiokuDB object:
        metadata =&gt; { data_type =&gt; "varchar" },
    );
    __PACKAGE__-&gt;set_primary_key('id');
    # enable a KiokuDB rel on the column:
    __PACKAGE__-&gt;kiokudb_column('metadata');</code></pre><p>Connect to the DSN:</p><pre><code>    my $dir = KiokuDB-&gt;connect(
        'dbi:SQLite:dbname=:memory:',
        schema =&gt; "MyApp::DB",
        create =&gt; 1,
    );
    # get the connect DBIC schema instance
    my $schema = $dir-&gt;backend-&gt;schema;</code></pre><p>Then you can freely refer to KiokuDB objects from your "Album" class:</p><pre><code>    $dir-&gt;txn_do(scope =&gt; 1, body =&gt; sub {
        $schema-&gt;resultset("Album")-&gt;create({
            title =&gt; "Blah blah",
            metadata =&gt; $any_object,
        });
    });</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the schema definition support code required for integrating an arbitrary DBIx::Class::Schema with KiokuDB::Backend::DBI.</p> <h3>REUSING AN EXISTING DBIx::Class SCHEMA</h3>
<p>The example in the Synopis assumes that you want to first set up a KiokuDB and than link that to some DBIx::Class classes. Another use case is that you already have a configured DBIx::Class Schema and want to tack KiokuDB onto it.</p>
<p>The trick here is to make sure to load the KiokuDB schema using &quot;__PACKAGE__-&gt;define_kiokudb_schema()&quot; in your Schema class:</p>

<pre>    package MyApp::DB;
    use base qw(DBIx::Class::Schema);
    __PACKAGE__-&gt;load_components(qw(Schema::KiokuDB));
    __PACKAGE__-&gt;define_kiokudb_schema();
    __PAKCAGE__-&gt;load_namespaces;
</pre>
<p>You can now get the KiokuDB directory handle like so:</p>

<pre>    my $dir = $schema-&gt;kiokudb_handle;
</pre>
<p>For a complete example take a look at <i>t/autovivify_handle.t</i>.</p> <h2>USAGE AND LIMITATIONS</h2>
<p>KiokuDB managed objects may hold references to row objects, resultsets (treated as saved searches, or results or cursor state is saved), result source handles, and the schema.</p>
<p>Foreign DBIx::Class objects, that is ones that originated from a schema that isn't the underlying schema are currently not supported, but this limitation may be lifted in the future.</p>
<p>All DBIC operations which may implicitly cause a lookup of a KIokuDB managed object require live object scope management, just as normal.</p>
<p>It is reccomended to use &quot;txn_do&quot; in KiokuDB because that will invoke the appropriate transaction hooks on both layers, as opposed to just in DBIx::Class.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::KiokuDB, KiokuDB::Backend::DBI.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
