---
title: "DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars(3)"
name: "dbix-class-storage-dbi-sybase-ase-nobindvars"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-ase-nobindvars/"
description: "DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars – Storage::DBI subclass for Sybase ASE without placeholder support"
---

<p>DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars – Storage::DBI subclass for Sybase ASE without placeholder support</p> <h2>DESCRIPTION</h2>
<p>If you're using this driver then your version of Sybase or the libraries you use to connect to it do not support placeholders.</p>
<p>You can also enable this driver explicitly using:</p>

<pre>  my $schema = SchemaClass-&gt;clone;
  $schema-&gt;storage_type('::DBI::Sybase::ASE::NoBindVars');
  $schema-&gt;connect($dsn, $user, $pass, \%opts);
</pre>
<p>See the discussion in &quot;Using ? Placeholders &amp; bind parameters to $sth-&gt;execute&quot; in DBD::Sybase for details on the pros and cons of using placeholders with this particular driver.</p>
<p>One advantage of not using placeholders is that &quot;select @@identity&quot; will work for obtaining the last insert id of an &quot;IDENTITY&quot; column, instead of having to do &quot;select max(col)&quot; in a transaction as the base Sybase driver does.</p>
<p>When using this driver, bind variables will be interpolated (properly quoted of course) into the SQL query itself, without using placeholders.</p>
<p>The caching of prepared statements is also explicitly disabled, as the interpolation renders it useless.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
