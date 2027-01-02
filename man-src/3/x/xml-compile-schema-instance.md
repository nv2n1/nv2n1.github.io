---
title: "XML::Compile::Schema::Instance(3)"
name: "xml-compile-schema-instance"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema-instance/"
description: "XML::Compile::Schema::Instance – Represents one schema"
---

<p>XML::Compile::Schema::Instance – Represents one schema</p> <h2>SYNOPSIS</h2>
<pre><code> # Used internally by XML::Compile::Schema
 my $schema = XML::Compile::Schema::Instance-&gt;new($xml);</code></pre><h2>DESCRIPTION</h2>
<p>This module collect information from one schema, and helps to process it.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>new</b>($top, %options)</dt> 
<dd>Gets the top of an XML::LibXML tree, which must be a schema element. The tree is parsed: the information collected.  <pre> -Option                --Default
  attribute_form_default  &lt;undef&gt;
  element_form_default    &lt;undef&gt;
  filename                undef
  source                  undef
  target_namespace        &lt;undef&gt;
    </pre> </dd>
</dl> <dl> 
<dt>attribute_form_default =&gt; 'qualified'|'unqualified'</dt> 
 
<dt>element_form_default =&gt; 'qualified'|'unqualified'</dt> 
<dd>Overrule the default as found in the schema. Many old schemas (like WSDL11 and SOAP11) do not specify the default in the schema but only in the text.</dd> 
<dt>filename =&gt; FILENAME</dt> 
<dd>When the source is some file, this is its name.</dd> 
<dt>source =&gt; STRING</dt> 
<dd>An indication where this information came from.</dd> 
<dt>target_namespace =&gt; NAMESPACE</dt> 
<dd>Overrule or set the target namespace.</dd>
</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>attributeGroups</b>()</dt> 
<dd>Returns a list of all defined attribute groups.</dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Returns a lost of all globally defined attribute names.</dd> 
<dt>$obj-&gt;<b>complexTypes</b>()</dt> 
<dd>Returns a list with all complexType names.</dd> 
<dt>$obj-&gt;<b>element</b>($uri)</dt> 
<dd>Returns one global element definition.</dd> 
<dt>$obj-&gt;<b>elements</b>()</dt> 
<dd>Returns a list of all globally defined element names.</dd> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
 
<dt>$obj-&gt;<b>groups</b>()</dt> 
<dd>Returns a list of all defined model groups.</dd> 
<dt>$obj-&gt;<b>schema</b>()</dt> 
 
<dt>$obj-&gt;<b>schemaInstance</b>()</dt> 
 
<dt>$obj-&gt;<b>schemaNamespace</b>()</dt> 
 
<dt>$obj-&gt;<b>sgs</b>()</dt> 
<dd>Returns a HASH with the base-type as key and an ARRAY of types which extend it.</dd> 
<dt>$obj-&gt;<b>simpleTypes</b>()</dt> 
<dd>Returns a list with all simpleType names.</dd> 
<dt>$obj-&gt;<b>source</b>()</dt> 
 
<dt>$obj-&gt;<b>targetNamespace</b>()</dt> 
 
<dt>$obj-&gt;<b>tnses</b>()</dt> 
<dd>A schema can defined more than one target namespace, where recent schema spec changes provide a targetNamespace attribute.</dd> 
<dt>$obj-&gt;<b>type</b>($uri)</dt> 
<dd>Returns the type definition with the specified name.</dd> 
<dt>$obj-&gt;<b>types</b>()</dt> 
<dd>Returns a list of all simpleTypes and complexTypes</dd>
</dl> <h3>Index</h3>
<dl> 
<dt>$obj-&gt;<b>find</b>($kind, $fullname)</dt> 
<dd>Returns the definition for the object of $kind, with $fullname. <p>example: of find</p>  <pre>  my $attr = $instance-&gt;find(attribute =&gt; '{myns}my_global_attr');
    </pre> </dd> 
<dt>$obj-&gt;<b>importLocations</b>($ns)</dt> 
<dd>Returns a list of all schemaLocations specified with the import $ns (one of the values returned by <b>imports()</b>).</dd> 
<dt>$obj-&gt;<b>imports</b>()</dt> 
<dd>Returns a list with all namespaces which need to be imported.</dd> 
<dt>$obj-&gt;<b>includeLocations</b>()</dt> 
<dd>Returns a list of all schemaLocations which where specified with include statements.</dd> 
<dt>$obj-&gt;<b>printIndex</b>( [$fh], %options )</dt> 
<dd>Prints an overview over the defined objects within this schema to the selected $fh.  <pre> -Option       --Default
  kinds          &lt;all&gt;
  list_abstract  &lt;true&gt;
    </pre> </dd>
</dl> <dl> 
<dt>kinds =&gt; KIND|ARRAY-of-KIND</dt> 
<dd>Which KIND of definitions would you like to see. Pick from &quot;element&quot;, &quot;attribute&quot;, &quot;simpleType&quot;, &quot;complexType&quot;, &quot;attributeGroup&quot;, and &quot;group&quot;.</dd> 
<dt>list_abstract =&gt; BOOLEAN</dt> 
<dd>Show abstract elements, or skip them (because they cannot be instantiated anyway).</dd>
</dl>  <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
