---
title: "DBIx::Class::Storage::DBI::ACCESS(3)"
name: "dbix-class-storage-dbi-access"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-access/"
description: "DBIx::Class::Storage::DBI::ACCESS – Support specific to MS Access"
---

<p>DBIx::Class::Storage::DBI::ACCESS – Support specific to MS Access</p> <h2>DESCRIPTION</h2>
<p>This is the base class for Microsoft Access support.</p>
<p>This driver supports last_insert_id, empty inserts for tables with &quot;AUTOINCREMENT&quot; columns, nested transactions via auto_savepoint, &quot;GUID&quot; columns via DBIx::Class::Storage::DBI::UniqueIdentifier.</p> <h2>SUPPORTED VERSIONS</h2>
<p>This module has currently only been tested on MS Access 2010.</p>
<p>Information about how well it works on different version of MS Access is welcome (write the mailing list, or submit a ticket to RT if you find bugs.)</p> <h2>USING GUID COLUMNS</h2>
<p>If you have &quot;GUID&quot; PKs or other &quot;GUID&quot; columns with auto_nextval you will need to set a new_guid callback, like so:</p>

<pre>  $schema-&gt;storage-&gt;new_guid(sub { Data::GUID-&gt;new-&gt;as_string });
</pre>
<p>Under Catalyst you can use code similar to this in your Catalyst::Model::DBIC::Schema &quot;Model.pm&quot;:</p>

<pre>  after BUILD =&gt; sub {
    my $self = shift;
    $self-&gt;storage-&gt;new_guid(sub { Data::GUID-&gt;new-&gt;as_string });
  };
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
