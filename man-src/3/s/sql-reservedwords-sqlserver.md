---
title: "SQL::ReservedWords::SQLServer(3)"
name: "sql-reservedwords-sqlserver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-reservedwords-sqlserver/"
description: "SQL::ReservedWords::SQLServer – Reserved SQL words by SQL Server"
---

<p>SQL::ReservedWords::SQLServer – Reserved SQL words by SQL Server</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( SQL::ReservedWords::SQLServer-&gt;is_reserved( $word ) ) {
       print "$word is a reserved SQL Server word!";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Determine if words are reserved by SQL Server.</p> <h2>METHODS</h2>
<dl> 
<dt>is_reserved( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQL Server 7, 2000 or 2005.</dd> 
<dt>is_reserved_by_sqlserver7( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQL Server 7.</dd> 
<dt>is_reserved_by_sqlserver2000( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQL Server 2000.</dd> 
<dt>is_reserved_by_sqlserver2005( $word )</dt> 
<dd>Returns a boolean indicating if $word is reserved by SQL Server 2005.</dd> 
<dt>reserved_by( $word )</dt> 
<dd>Returns a list with SQL Server versions that reserves $word.</dd> 
<dt>words</dt> 
<dd>Returns a list with all reserved words.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default. Following subroutines can be exported:</p>
<dl> 
<dt>is_reserved</dt> 
 
<dt>is_reserved_by_sqlserver7</dt> 
 
<dt>is_reserved_by_sqlserver2000</dt> 
 
<dt>is_reserved_by_sqlserver2005</dt> 
 
<dt>reserved_by</dt> 
 
<dt>words</dt> 

</dl> <h2>SEE ALSO</h2>
<p>http://msdn2.microsoft.com/en-us/library/ms130214.aspx</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
