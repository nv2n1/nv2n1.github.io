---
title: "SQL::ReservedWords::SQLite(3)"
name: "sql-reservedwords-sqlite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-sqlite/"
description: "SQL::ReservedWords::SQLite – Reserved SQL words by SQLite"
---

<p>SQL::ReservedWords::SQLite – Reserved SQL words by SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::SQLite-&gt;is_reserved( $word ) ) {
       print "$word is a reserved SQLite word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by SQLite.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either SQLite 2 or 3.</dd> 
<dt>is_reserved_by_sqlite2( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQLite 2.</dd> 
<dt>is_reserved_by_sqlite3( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQLite 3.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with SQLite versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_sqlite2</dt> 
 
<dt>is_reserved_by_sqlite3</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://www.sqlite.org/docs.html&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
