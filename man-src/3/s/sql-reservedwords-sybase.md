---
title: "SQL::ReservedWords::Sybase(3)"
name: "sql-reservedwords-sybase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-sybase/"
description: "SQL::ReservedWords::Sybase – Reserved SQL words by Sybase"
---

<p>SQL::ReservedWords::Sybase – Reserved SQL words by Sybase</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::Sybase-&gt;is_reserved( $word ) ) {
       print "$word is a reserved Sybase word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by Sybase.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either Sybase ASE 12 or 15.</dd> 
<dt>is_reserved_by_ase12( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Sybase ASE 12.</dd> 
<dt>is_reserved_by_ase15( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Sybase ASE 15.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with Sybase versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_ase12</dt> 
 
<dt>is_reserved_by_ase15</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://infocenter.sybase.com/help/&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
