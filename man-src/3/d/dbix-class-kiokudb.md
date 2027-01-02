---
title: "DBIx::Class::KiokuDB(3)"
name: "dbix-class-kiokudb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-kiokudb/"
description: "DBIx::Class::KiokuDB – Refer to KiokuDB objects from DBIx::Class tables."
---

<p>DBIx::Class::KiokuDB – Refer to KiokuDB objects from DBIx::Class tables.</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>SYNOPSIS</h2>
<p>See DBIx::Class::Schema::KiokuDB.</p><pre><code>    package MyApp::DB::Result::Album;
    use base qw(DBIx::Class);
    __PACKAGE__&gt;load_components(qw(Core KiokuDB));
    __PACKAGE__-&gt;table('album');
    __PACKAGE__-&gt;add_columns(
        id =&gt; { data_type =&gt; "integer" },
        title =&gt; { data_type =&gt; "varchar" },
        # the foreign key for the KiokuDB object:
        metadata =&gt; { data_type =&gt; "varchar" },
    );
    __PACKAGE__-&gt;set_primary_key('id');
    # enable a KiokuDB rel on the column:
    __PACKAGE__-&gt;kiokudb_column('metadata');</code></pre><h2>DESCRIPTION</h2>
<p>This DBIx::Class component provides the code necessary for DBIx::Class::Row objects to refer to KiokuDB objects stored in KiokuDB::Backend::DBI.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>kiokudb_column $rel</dt> 
<dd>Declares a relationship to any KiokuDB object. <p>In future versions adding relationships to different sub-collections will be possible as well.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>store</dt> 
<dd>A convenience method that calls &quot;store&quot; in KiokuDB on all referenced KiokuDB objects, and then invokes &quot;insert_or_update&quot; on $self.</dd> 
<dt>get_kiokudb_column $col</dt> 
 
<dt>set_kiokudb_column $col, $obj</dt> 
 
<dt>store_kiokudb_column $col, $obj</dt> 
<dd>See DBIx::Class::Row.</dd>
</dl> <h2>OVERRIDDEN METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Recognizes objects passed in as column values, much like standard relationships do.</dd> 
<dt>insert</dt> 
<dd>Also calls &quot;insert&quot; in KiokuDB on all referenced objects that are not in the KiokuDB storage.</dd> 
<dt>update</dt> 
<dd>Adds a check to ensure that all referenced KiokuDB objects are in storage.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
