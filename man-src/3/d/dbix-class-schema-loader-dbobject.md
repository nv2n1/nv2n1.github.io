---
title: "DBIx::Class::Schema::Loader::DBObject(3)"
name: "dbix-class-schema-loader-dbobject"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbobject/"
description: "DBIx::Class::Schema::Loader::DBObject – Base Class for Database Objects Such as Tables and Views in DBIx::Class::Schema::Loader"
---

<p>DBIx::Class::Schema::Loader::DBObject – Base Class for Database Objects Such as Tables and Views in DBIx::Class::Schema::Loader</p> <h2>METHODS</h2> <h3>loader</h3>
<p>The loader object this object is associated with, this is a required parameter to &quot;new&quot;.</p> <h3>name</h3>
<p>Name of the object. The object stringifies to this value.</p> <h3>new</h3>
<p>The constructor, takes &quot;loader&quot;, &quot;name&quot;, &quot;schema&quot;, and &quot;ignore_schema&quot; as key-value parameters.</p> <h3>clone</h3>
<p>Make a shallow copy of the object.</p> <h3>schema</h3>
<p>The schema (or owner) of the object. Returns nothing if &quot;ignore_schema&quot; is true.</p> <h3>ignore_schema</h3>
<p>Set to true to make &quot;schema&quot; and &quot;sql_name&quot; not use the defined &quot;schema&quot;. Does not affect &quot;dbic_name&quot; (for qualify_objects testing on SQLite.)</p> <h2>sql_name</h2>
<p>Returns the properly quoted full identifier with &quot;schema&quot; and &quot;name&quot;.</p> <h2>dbic_name</h2>
<p>Returns a value suitable for the &quot;__PACKAGE__-&gt;table&quot; call in DBIx::Class Result files.</p> <h3>name_parts</h3>
<p>Returns an arrayref of the values returned by the methods specified in the moniker_parts of the &quot;loader&quot; object. The object arrayrefifies to this value.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader::Table, DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
