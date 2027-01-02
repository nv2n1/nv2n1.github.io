---
title: "xmlsort(1)"
name: "xmlsort"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlsort/"
description: "xmlsort – sorts 'records' in XML files"
---

<p>xmlsort – sorts 'records' in XML files</p> <h2>SYNOPSIS</h2>
<pre><code>  xmlsort -r=&lt;recordname&gt; [ &lt;other options&gt; ] [ &lt;filename&gt; ]
  Options:
   -r &lt;name&gt;  name of the elements to be sorted
   -k &lt;keys&gt;  child nodes to be used as sort keys
   -i         ignore case when sorting
   -s         normalise whitespace when comparing sort keys
   -t &lt;dir&gt;   buffer records to named directory rather than in memory
   -m &lt;bytes&gt; set memory chunk size for disk buffering
   -h         help - display the full documentation
  Example:
   xmlsort -r 'person' -k 'lastname;firstname' -i -s in.xml &gt;out.xml</code></pre><h2>DESCRIPTION</h2>
<p>This script takes an XML document either on STDIN or from a named file and writes a sorted version of the file to STDOUT. The &quot;-r&quot; option should be used to identify 'records' in the document - the bits you want sorted. Elements before and after the records will be unaffected by the sort.</p> <h2>OPTIONS</h2>
<p>Here is a brief summary of the command line options (and the XML::Filter::Sort options which they correspond to). For more details see XML::Filter::Sort.</p>
<dl> 
<dt>-r &lt;recordname&gt; (Record)</dt> 
<dd>The name of the elements to be sorted. This can be a simple element name like 'person' or a pathname like 'employees/person' (only person elements contained directly within an employees element).</dd> 
<dt>-k &lt;keys&gt; (Keys)</dt> 
<dd>Semicolon separated list of elements (or attributes) within a record which should be used as sort keys. Each key can optionally be followed by 'alpha' or 'num' to indicate alphanumeric of numeric sorting and 'asc' or 'desc' for ascending or descending order (eg: -k 'lastname;firstname;age,n,d').</dd> 
<dt>-i (IgnoreCase)</dt> 
<dd>This option makes sort comparisons case insensitive.</dd> 
<dt>-s (NormaliseKeySpace)</dt> 
<dd>By default all whitespace in the sort key elements is considered significant. Specifying -s will case leading and trailing whitespace to be stripped and internal whitespace runs to be collapsed to a single space.</dd> 
<dt>-t &lt;directory&gt; (TempDir)</dt> 
<dd>When sorting large documents, it may be prudent to use disk buffering rather than memory buffering. This option allows you to specify where temporary files should be written.</dd> 
<dt>-m &lt;bytes&gt; (MaxMem)</dt> 
<dd>If you use the -t option to enable disk buffering, records will be collected in memory in 'chunks' of up to about 10 megabytes before being sorted and spooled to temporary files. This option allows you to specify a larger chunk size. A suffix of K or M indicates kilobytes or megabytes respectively.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This script uses the following modules:</p>

<pre>  XML::SAX::ParserFactory
  XML::Filter::Sort
  XML::SAX::Writer
</pre> <h2>AUTHOR</h2>
<p>Grant McLean &lt;grantm@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Grant McLean. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
