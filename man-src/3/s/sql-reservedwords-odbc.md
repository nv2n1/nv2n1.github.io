---
title: "SQL::ReservedWords::ODBC(3)"
name: "sql-reservedwords-odbc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-odbc/"
description: "SQL::ReservedWords::ODBC – Reserved SQL words by ODBC"
---

<p>SQL::ReservedWords::ODBC – Reserved SQL words by ODBC</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::ODBC-&gt;is_reserved( $word ) ) {
       print "$word is a reserved ODBC word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by ODBC.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by ODBC 3.0.</dd> 
<dt>is_reserved_by_odbc3( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by ODBC 3.0.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with ODBC versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_odbc3</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords.</p>
<p>Microsoft ODBC 3.0 Programmer's Reference, Volume 2, Appendix C.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
