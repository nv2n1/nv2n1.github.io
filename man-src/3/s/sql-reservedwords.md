---
title: "SQL::ReservedWords(3)"
name: "sql-reservedwords"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords/"
description: "SQL::ReservedWords – Reserved SQL words by ANSI/ISO"
---

<p>SQL::ReservedWords – Reserved SQL words by ANSI/ISO</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords-&gt;is_reserved( $word ) ) {
       print "$word is a reserved SQL word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by ANSI/ISO SQL standard.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either &quot;SQL:1992&quot;, &quot;SQL:1999&quot; or &quot;SQL:2003&quot;.</dd> 
<dt>is_reserved_by_sql1992( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by &quot;SQL:1992&quot;.</dd> 
<dt>is_reserved_by_sql1999( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by &quot;SQL:1999&quot;.</dd> 
<dt>is_reserved_by_sql2003( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by &quot;SQL:2003&quot;.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with SQL standards that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_sql1992</dt> 
 
<dt>is_reserved_by_sql1999</dt> 
 
<dt>is_reserved_by_sql2003</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords::DB2</p>
<p>SQL::ReservedWords::MySQL</p>
<p>SQL::ReservedWords::ODBC</p>
<p>SQL::ReservedWords::Oracle</p>
<p>SQL::ReservedWords::PostgreSQL</p>
<p>SQL::ReservedWords::SQLite</p>
<p>SQL::ReservedWords::SQLServer</p>
<p>ISO/IEC 9075:1992 Database languages -- SQL</p>
<p>ISO/IEC 9075-2:1999 Database languages -- SQL -- Part 2: Foundation (SQL/Foundation)</p>
<p>ISO/IEC 9075-2:2003 Database languages -- SQL -- Part 2: Foundation (SQL/Foundation)</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
