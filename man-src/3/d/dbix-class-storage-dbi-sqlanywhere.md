---
title: "DBIx::Class::Storage::DBI::SQLAnywhere(3)"
name: "dbix-class-storage-dbi-sqlanywhere"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sqlanywhere/"
description: "DBIx::Class::Storage::DBI::SQLAnywhere – Driver for SQL Anywhere"
---

<p>DBIx::Class::Storage::DBI::SQLAnywhere – Driver for SQL Anywhere</p> <h2>DESCRIPTION</h2>
<p>This class implements autoincrements for SQL Anywhere and provides DBIx::Class::InflateColumn::DateTime support and support for the &quot;uniqueidentifier&quot; type (via DBIx::Class::Storage::DBI::SQLAnywhere::Cursor.)</p>
<p>You need the &quot;DBD::SQLAnywhere&quot; driver that comes with the SQL Anywhere distribution, <b>NOT</b> the one on CPAN. It is usually under a path such as:</p>

<pre>  /opt/sqlanywhere11/sdk/perl
</pre>
<p>Recommended connect_info settings:</p>

<pre>  on_connect_call =&gt; 'datetime_setup'
</pre> <h2>METHODS</h2> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>    on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set the date and timestamp formats (as temporary options for the session) for use with DBIx::Class::InflateColumn::DateTime.</p>
<p>The &quot;TIMESTAMP&quot; data type supports up to 6 digits after the decimal point for second precision. The full precision is used.</p>
<p>The &quot;DATE&quot; data type supposedly stores hours and minutes too, according to the documentation, but I could not get that to work. It seems to only store the date.</p>
<p>You will need the DateTime::Format::Strptime module for inflation to work.</p> <h2>MAXIMUM CURSORS</h2>
<p>A DBIx::Class application can use a lot of cursors, due to the usage of prepare_cached.</p>
<p>The default cursor maximum is 50, which can be a bit too low. This limit can be turned off (or increased) by the DBA by executing:</p>

<pre>  set option max_statement_count = 0
  set option max_cursor_count    = 0
</pre>
<p>Highly recommended.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
