---
title: "DBIx::Class::UTF8Columns(3)"
name: "dbix-class-utf8columns"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-utf8columns/"
description: "DBIx::Class::UTF8Columns – Force UTF8 (Unicode) flag on columns (DEPRECATED)"
---

<p>DBIx::Class::UTF8Columns – Force UTF8 (Unicode) flag on columns (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code>    package Artist;
    use base 'DBIx::Class::Core';
    __PACKAGE__-&gt;load_components(qw/UTF8Columns/);
    __PACKAGE__-&gt;utf8_columns(qw/name description/);
    # then belows return strings with utf8 flag
    $artist-&gt;name;
    $artist-&gt;get_column('description');</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to get and store utf8 (unicode) column data in a database that does not natively support unicode. It ensures that column data is correctly serialised as a byte stream when stored and de-serialised to unicode strings on retrieval.</p>

<pre>  THE USE OF THIS MODULE (AND ITS COUSIN DBIx::Class::ForceUTF8) IS VERY
  STRONGLY DISCOURAGED, PLEASE READ THE WARNINGS BELOW FOR AN EXPLANATION.
</pre>
<p>If you want to continue using this module and do not want to receive further warnings set the environment variable &quot;DBIC_UTF8COLUMNS_OK&quot; to a true value.</p> <h3>Warning - Module does not function properly on create/insert</h3>
<p>Recently (April 2010) a bug was found deep in the core of DBIx::Class which affects any component attempting to perform encoding/decoding by overloading store_column and get_columns. As a result of this problem create sends the original column values to the database, while update sends the encoded values. DBIx::Class::UTF8Columns and DBIx::Class::ForceUTF8 are both affected by this bug.</p>
<p>It is unclear how this bug went undetected for so long (it was introduced in March 2006), No attempts to fix it will be made while the implications of changing such a fundamental behavior of DBIx::Class are being evaluated. However in this day and age you should not be using this module anyway as Unicode is properly supported by all major database engines, as explained below.</p>
<p>If you have specific questions about the integrity of your data in light of this development - please join us on IRC or the mailing list to further discuss your concerns with the team.</p> <h3>Warning - Native Database Unicode Support</h3>
<p>If your database natively supports Unicode (as does SQLite with the &quot;sqlite_unicode&quot; connect flag, MySQL with &quot;mysql_enable_utf8&quot; connect flag or Postgres with the &quot;pg_enable_utf8&quot; connect flag), then this component should <b>not</b> be used, and will corrupt unicode data in a subtle and unexpected manner.</p>
<p>It is far better to do Unicode support within the database if possible rather than converting data to and from raw bytes on every database round trip.</p> <h3>Warning - Component Overloading</h3>
<p>Note that this module overloads &quot;store_column&quot; in DBIx::Class::Row in a way that may prevent other components overloading the same method from working correctly. This component must be the last one before DBIx::Class::Row (which is provided by DBIx::Class::Core). DBIx::Class will detect such incorrect component order and issue an appropriate warning, advising which components need to be loaded differently.</p> <h2>SEE ALSO</h2>
<p>Template::Stash::ForceUTF8, DBIx::Class::UUIDColumns.</p> <h2>METHODS</h2> <h3>utf8_columns</h3> <h2>EXTENDED METHODS</h2> <h3>get_column</h3> <h3>get_columns</h3> <h3>store_column</h3> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
