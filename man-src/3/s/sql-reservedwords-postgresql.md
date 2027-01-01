---
title: "SQL::ReservedWords::PostgreSQL(3)"
name: "sql-reservedwords-postgresql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-postgresql/"
description: "SQL::ReservedWords::PostgreSQL – Reserved SQL words by PostgreSQL"
---

<p>SQL::ReservedWords::PostgreSQL – Reserved SQL words by PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::PostgreSQL-&gt;is_reserved( $word ) ) {
       print "$word is a reserved PostgreSQL word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by PostgreSQL.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either PostgreSQL 7.3, 7.4, 8.0 or 8.1.</dd> 
<dt>is_reserved_by_postgresql7( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either PostgreSQL 7.3 or 7.4.</dd> 
<dt>is_reserved_by_postgresql8( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either PostgreSQL 8.0 or 8.1.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with PostgreSQL versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_postgresql7</dt> 
 
<dt>is_reserved_by_postgresql8</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://www.postgresql.org/docs/manuals/&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
