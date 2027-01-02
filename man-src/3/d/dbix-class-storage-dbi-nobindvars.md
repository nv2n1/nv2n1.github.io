---
title: "DBIx::Class::Storage::DBI::NoBindVars(3)"
name: "dbix-class-storage-dbi-nobindvars"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-nobindvars/"
description: "DBIx::Class::Storage::DBI::NoBindVars – Sometime DBDs have poor to no support for bind variables"
---

<p>DBIx::Class::Storage::DBI::NoBindVars – Sometime DBDs have poor to no support for bind variables</p> <h2>DESCRIPTION</h2>
<p>This class allows queries to work when the DBD or underlying library does not support the usual &quot;?&quot; placeholders, or at least doesn't support them very well, as is the case with DBD::Sybase</p> <h2>METHODS</h2> <h3>connect_info</h3>
<p>We can't cache very effectively without bind variables, so force the &quot;disable_sth_caching&quot; setting to be turned on when the connect info is set.</p> <h3>_prep_for_execute</h3>
<p>Manually subs in the values for the usual &quot;?&quot; placeholders.</p> <h3>interpolate_unquoted</h3>
<p>This method is called by &quot;_prep_for_execute&quot; for every column in order to determine if its value should be quoted or not. The arguments are the current column data type and the actual bind value. The return value is interpreted as: true - do not quote, false - do quote. You should override this in you Storage::DBI::&lt;database&gt; subclass, if your RDBMS does not like quotes around certain datatypes (e.g. Sybase and integer columns). The default method returns false, except for integer datatypes paired with values containing nothing but digits.</p>

<pre> WARNING!!!
 Always validate that the bind-value is valid for the current datatype.
 Otherwise you may very well open the door to SQL injection attacks.
</pre> <h3>_prep_interpolated_value</h3>
<p>Given a datatype and the value to be inserted directly into a SQL query, returns the necessary string to represent that value (by e.g. adding a '$' sign)</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
