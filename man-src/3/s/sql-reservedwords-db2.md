---
title: "SQL::ReservedWords::DB2(3)"
name: "sql-reservedwords-db2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-db2/"
description: "SQL::ReservedWords::DB2 – Reserved SQL words by DB2"
---

<p>SQL::ReservedWords::DB2 – Reserved SQL words by DB2</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::DB2-&gt;is_reserved( $word ) ) {
       print "$word is a reserved DB2 word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by DB2.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either DB2 5, 6, 7 or 8.</dd> 
<dt>is_reserved_by_db2v5( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by DB2 5.</dd> 
<dt>is_reserved_by_db2v6( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by DB2 6.</dd> 
<dt>is_reserved_by_db2v7( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by DB2 7.</dd> 
<dt>is_reserved_by_db2v8( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by DB2 8.</dd> 
<dt>is_reserved_by_db2v9( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by DB2 9.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with DB2 versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_db2v5</dt> 
 
<dt>is_reserved_by_db2v6</dt> 
 
<dt>is_reserved_by_db2v7</dt> 
 
<dt>is_reserved_by_db2v8</dt> 
 
<dt>is_reserved_by_db2v9</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://www-306.ibm.com/software/data/db2/udb/&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
