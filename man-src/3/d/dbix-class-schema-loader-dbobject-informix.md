---
title: "DBIx::Class::Schema::Loader::DBObject::Informix(3)"
name: "dbix-class-schema-loader-dbobject-informix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbobject-informix/"
description: "DBIx::Class::Schema::Loader::DBObject::Informix – Class for Database Objects for Informix Such as Tables and Views in DBIx::Class::Schema::Loader"
---

<p>DBIx::Class::Schema::Loader::DBObject::Informix – Class for Database Objects for Informix Such as Tables and Views in DBIx::Class::Schema::Loader</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of DBIx::Class::Schema::Loader::DBObject that adds support for fully qualified objects in Informix including both &quot;database&quot; and schema of the form:</p>

<pre>    database:owner.object_name
</pre> <h2>METHODS</h2> <h3>database</h3>
<p>The database name this object belongs to.</p>
<p>Returns undef if ignore_schema is set.</p> <h2>sql_name</h2>
<p>Returns the properly quoted full identifier with &quot;database&quot;, schema and name.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader::Table::Informix, DBIx::Class::Schema::Loader::DBObject, DBIx::Class::Schema::Loader::Table, DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
