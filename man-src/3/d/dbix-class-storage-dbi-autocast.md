---
title: "DBIx::Class::Storage::DBI::AutoCast(3)"
name: "dbix-class-storage-dbi-autocast"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-autocast/"
description: "DBIx::Class::Storage::DBI::AutoCast – Storage component for RDBMS requiring explicit placeholder typing"
---

<p>DBIx::Class::Storage::DBI::AutoCast – Storage component for RDBMS requiring explicit placeholder typing</p> <h2>SYNOPSIS</h2>
<pre><code>  $schema-&gt;storage-&gt;auto_cast(1);</code></pre><h2>DESCRIPTION</h2>
<p>In some combinations of RDBMS and DBD drivers (e.g. FreeTDS and Sybase) statements with values bound to columns or conditions that are not strings will throw implicit type conversion errors.</p>
<p>As long as a column data_type is defined and resolves to a base RDBMS native type via _native_data_type as defined in your Storage driver, the placeholder for this column will be converted to:</p>

<pre>  CAST(? as $mapped_type)
</pre>
<p>This option can also be enabled in connect_info as:</p>

<pre>  on_connect_call =&gt; ['set_auto_cast']
</pre> <h3>connect_call_set_auto_cast</h3>
<p>Executes:</p>

<pre>  $schema-&gt;storage-&gt;auto_cast(1);
</pre>
<p>on connection.</p>
<p>Used as:</p>

<pre>    on_connect_call =&gt; ['set_auto_cast']
</pre>
<p>in connect_info.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
