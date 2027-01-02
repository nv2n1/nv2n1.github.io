---
title: "SVN::Dump::Headers(3)"
name: "svn-dump-headers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump-headers/"
description: "SVN::Dump::Headers – Headers of a SVN dump record"
---

<p>SVN::Dump::Headers – Headers of a SVN dump record</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    # SVN::Dump::Headers objects are returned by the read_header_block()
    # method of SVN::Dump::Reader</code></pre><h2>DESCRIPTION</h2>
<p>A SVN::Dump::Headers object represents the headers of a SVN dump record.</p> <h2>METHODS</h2>
<p>SVN::Dump::Headers provides the following methods:</p>
<dl> 
<dt>new( [$hashref] )</dt> 
<dd>Create and return a new empty SVN::Dump::Headers object. <p>If $hashref is given (it can be a blessed hash reference), the keys from the hash are used to initialise the headers.</p> </dd> 
<dt>set($h, $v)</dt> 
<dd>Set the $h header to the value $v. <p>&quot;_&quot; can be used as a replacement for &quot;-&quot; in the header name.</p> </dd> 
<dt>get($h)</dt> 
<dd>Get the value of header $h. <p>&quot;_&quot; can be used as a replacement for &quot;-&quot; in the header name.</p> </dd> 
<dt><b>keys()</b></dt> 
<dd>Return the list of headers, in canonical order.</dd> 
<dt><b>as_string()</b></dt> 
<dd>Return a string that represents the record headers.</dd> 
<dt><b>type()</b></dt> 
<dd>It is possible to guess the record type from its headers. <p>This method returns a string that represents the record type. The string is one of &quot;revision&quot;, &quot;node&quot;, &quot;uuid&quot; or &quot;format&quot;.</p> <p>The method dies if it can't determine the record type.</p> </dd>
</dl> <h2>ENCAPSULATION</h2>
<p>When using SVN::Dump to manipulate a SVN dump, one should not directly access the SVN::Dump::Headers component of a SVN::Dump::Record, but use the &quot;set_header()&quot; and &quot;get_header()&quot; methods of the record object.</p> <h2>SEE ALSO</h2>
<p>SVN::Dump, SVN::Dump::Reader, SVN::Dump::Record.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2011 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
