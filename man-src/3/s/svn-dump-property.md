---
title: "SVN::Dump::Property(3)"
name: "svn-dump-property"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump-property/"
description: "SVN::Dump::Property – A property block from a svn dump"
---

<p>SVN::Dump::Property – A property block from a svn dump</p> <h2>VERSION</h2>
<p>version 0.08</p>  <h2>DESCRIPTION</h2>
<p>The SVN::Dump::Property class represents a property block in a svn dump.</p> <h2>METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new empty property block.</dd> 
<dt>set( $key =&gt; $value)</dt> 
<dd>Set the $key property with value $value.</dd> 
<dt>get( $key )</dt> 
<dd>Get the value of property $key.</dd> 
<dt>delete( @keys )</dt> 
<dd>Delete the keys @keys. Behaves like the builtin &quot;delete()&quot; on a hash.</dd> 
<dt><b>keys()</b></dt> 
<dd>Return the property block keys, in the order they were entered.</dd> 
<dt><b>values()</b></dt> 
<dd>Return the property block values, in the order they were entered.</dd> 
<dt><b>as_string()</b></dt> 
<dd>Return a string representation of the property block.</dd>
</dl> <h2>SEE ALSO</h2>
<p>SVN::Dump, SVN::Dump::Record.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2013 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
