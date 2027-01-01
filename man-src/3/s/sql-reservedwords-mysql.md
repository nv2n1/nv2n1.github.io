---
title: "SQL::ReservedWords::MySQL(3)"
name: "sql-reservedwords-mysql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-mysql/"
description: "SQL::ReservedWords::MySQL – Reserved SQL words by MySQL"
---

<p>SQL::ReservedWords::MySQL – Reserved SQL words by MySQL</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::MySQL-&gt;is_reserved( $word ) ) {
       print "$word is a reserved MySQL word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by MySQL.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either MySQL 3.2, 4.0, 4.1, 5.0 or 5.1.</dd> 
<dt>is_reserved_by_mysql3( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by MySQL 3.2.</dd> 
<dt>is_reserved_by_mysql4( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either MySQL 4.0 or 4.1.</dd> 
<dt>is_reserved_by_mysql5( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either MySQL 5.0 or 5.1.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with MySQL versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_mysql3</dt> 
 
<dt>is_reserved_by_mysql4</dt> 
 
<dt>is_reserved_by_mysql5</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://dev.mysql.com/doc/&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
