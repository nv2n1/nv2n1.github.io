---
title: "SQL::ReservedWords::Oracle(3)"
name: "sql-reservedwords-oracle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-oracle/"
description: "SQL::ReservedWords::Oracle – Reserved SQL words by Oracle"
---

<p>SQL::ReservedWords::Oracle – Reserved SQL words by Oracle</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::Oracle-&gt;is_reserved( $word ) ) {
       print "$word is a reserved Oracle word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by Oracle Database.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by either Oracle7, Oracle8i, Oracle9i or Oracle10g.</dd> 
<dt>is_reserved_by_oracle7( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Oracle7.</dd> 
<dt>is_reserved_by_oracle8( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Oracle8i.</dd> 
<dt>is_reserved_by_oracle9( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Oracle9i.</dd> 
<dt>is_reserved_by_oracle10( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by Oracle10g.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with Oracle versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_oracle7</dt> 
 
<dt>is_reserved_by_oracle8</dt> 
 
<dt>is_reserved_by_oracle9</dt> 
 
<dt>is_reserved_by_oracle10</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>SQL::ReservedWords</p>
<p>&lt;http://www.oracle.com/technology/documentation/&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
