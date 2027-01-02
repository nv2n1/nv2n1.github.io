---
title: "Data::DumpXML(3)"
name: "data-dumpxml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumpxml/"
description: "Data::DumpXML – Dump arbitrary data structures as XML"
---

<p>Data::DumpXML – Dump arbitrary data structures as XML</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::DumpXML qw(dump_xml);
 $xml = dump_xml(@list)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a single function called <b>dump_xml()</b> that takes a list of Perl values as its argument and produces a string as its result. The string returned is an XML document that represents any Perl data structures passed to the function. Reference loops are handled correctly.</p>
<p>The following data model is used:</p>

<pre>   data : scalar*
   scalar = undef | str | ref | alias
   ref : scalar | array | hash | glob | code
   array: scalar*
   hash: (key scalar)*
</pre>
<p>The distribution comes with an XML schema and a DTD that more formally describe this structure.</p>
<p>As an example of the XML documents produced, the following call:</p>

<pre>  $a = bless [1,2], &quot;Foo&quot;;
  dump_xml($a);
</pre>
<p>produces:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;US-ASCII&quot;?&gt;
  &lt;data xmlns=&quot;http://www.cpan.org/.../Data-DumpXML.xsd&quot;&gt;
   &lt;ref&gt;
    &lt;array class=&quot;Foo&quot;&gt;
     &lt;str&gt;1&lt;/str&gt;
     &lt;str&gt;2&lt;/str&gt;
    &lt;/array&gt;
   &lt;/ref&gt;
  &lt;/data&gt;
</pre>
<p>If <b>dump_xml()</b> is called in a void context, then the dump is printed on STDERR automatically. For compatibility with &quot;Data::Dump&quot;, there is also an alias for <b>dump_xml()</b> called simply <b>dump()</b>.</p>
<p>&quot;Data::DumpXML::Parser&quot; is a class that can restore data structures dumped by <b>dump_xml()</b>.</p> <h3>Configuration variables</h3>
<p>The generated XML is influenced by a set of configuration variables. If you modify them, then it is a good idea to localize the effect. For example:</p>

<pre>  sub my_dump_xml {
      local $Data::DumpXML::INDENT = &quot;&quot;;
      local $Data::DumpXML::XML_DECL = 0;
      local $Data::DumpXML::DTD_LOCATION = &quot;&quot;;
      local $Data::DumpXML::NS_PREFIX = &quot;dumpxml&quot;;
      return dump_xml(@_);
  }
</pre>
<p>The variables are:</p>
<dl> 
<dt>$Data::DumpXML::INDENT</dt> 
<dd>You can set the variable $Data::DumpXML::INDENT to control the amount of indenting. The variable contains the whitespace you want to be used for each level of indenting. The default is a single space. To suppress indenting, set it to &quot;&quot;.</dd> 
<dt>$Data::DumpXML::INDENT_STYLE</dt> 
<dd>This variable controls where end element are placed. If you set this variable to the value &quot;Lisp&quot; then end tags are not prefixed by NL. This give a more compact output.</dd> 
<dt>$Data::DumpXML::XML_DECL</dt> 
<dd>This boolean variable controls whether an XML declaration should be prefixed to the output. The XML declaration is the &lt;?xml ...?&gt; thingy. The default is 1. Set this value to 0 to suppress the declaration.</dd> 
<dt>$Data::DumpXML::NAMESPACE</dt> 
<dd>This variable contains the namespace used for the XML elements. The default is to let this be a URI that actually resolve to the XML schema on CPAN. Set it to &quot;&quot; to disable use of namespaces.</dd> 
<dt>$Data::DumpXML::NS_PREFIX</dt> 
<dd>This variable contains the namespace prefix to use on the elements. The default is &quot;&quot;, which means that a default namespace will be declared.</dd> 
<dt>$Data::DumpXML::SCHEMA_LOCATION</dt> 
<dd>This variable contains the location of the XML schema. If this variable is non-empty, then an &quot;xsi:schemaLocation&quot; attribute is added to the top level &quot;data&quot; element. The default is not to include this, as the location can be inferred from the default XML namespace used.</dd> 
<dt>$Data::DumpXML::DTD_LOCATION</dt> 
<dd>This variable contains the location of the DTD. If this variable is non-empty, then a &lt;!DOCTYPE ...&gt; is included in the output. The default is to point to the DTD on CPAN. Set it to &quot;&quot; to suppress the &lt;!DOCTYPE ...&gt; line.</dd>
</dl> <h2>BUGS</h2>
<p>Class names with 8-bit characters are dumped as Latin-1, but converted to UTF-8 when restored by the Data::DumpXML::Parser.</p>
<p>The content of globs and subroutines are not dumped. They are restored as the strings &quot;** glob **&quot; and &quot;** code **&quot;.</p>
<p>LVALUE and IO objects are not dumped at all. They simply disappear from the restored data structure.</p> <h2>SEE ALSO</h2>
<p>Data::DumpXML::Parser, XML::Parser, XML::Dumper, Data::Dump</p> <h2>AUTHORS</h2>
<p>The &quot;Data::DumpXML&quot; module is written by Gisle Aas &lt;gisle@aas.no&gt;, based on &quot;Data::Dump&quot;.</p>
<p>The &quot;Data::Dump&quot; module was written by Gisle Aas, based on &quot;Data::Dumper&quot; by Gurusamy Sarathy &lt;gsar@umich.edu&gt;.</p>

<pre> Copyright 1998-2003 Gisle Aas.
 Copyright 1996-1998 Gurusamy Sarathy.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
