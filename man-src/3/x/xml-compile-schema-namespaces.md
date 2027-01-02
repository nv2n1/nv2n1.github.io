---
title: "XML::Compile::Schema::NameSpaces(3)"
name: "xml-compile-schema-namespaces"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema-namespaces/"
description: "XML::Compile::Schema::NameSpaces – Connect name-spaces from schemas"
---

<p>XML::Compile::Schema::NameSpaces – Connect name-spaces from schemas</p> <h2>SYNOPSIS</h2>
<pre><code> # Used internally by XML::Compile::Schema
 my $nss = XML::Compile::Schema::NameSpaces-&gt;new;
 $nss-&gt;add($schema);</code></pre><h2>DESCRIPTION</h2>
<p>This module keeps overview on a set of namespaces, collected from various schema files. Per XML namespace, it will collect a list of fragments which contain definitions for the namespace, each fragment comes from a different source. These fragments are searched in reverse order when an element or type is looked up (the last definitions overrule the older definitions).</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>new</b>(%options)</dt> 

</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>( $schema, [$schemas] )</dt> 
<dd>Add XML::Compile::Schema::Instance objects to the internal knowledge of this object.</dd> 
<dt>$obj-&gt;<b>allSchemas</b>()</dt> 
<dd>Returns a list of all known schema instances.</dd> 
<dt>$obj-&gt;<b>doesExtend</b>($exttype, $basetype)</dt> 
<dd>Returns true when $exttype extends $basetype.</dd> 
<dt>$obj-&gt;<b>find</b>($kind, $address|&lt;$uri,$name&gt;, %options)</dt> 
<dd>Lookup the definition for the specified $kind of definition: the name of a global element, global attribute, attributeGroup or model group. The $address is constructed as &quot; {uri}name &quot; or as separate $uri and $name.  <pre> -Option      --Default
  include_used  &lt;true&gt;
    </pre> </dd>
</dl> <dl> 
<dt>include_used =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>findID</b>( $address|&lt;$uri,$id&gt; )</dt> 
<dd>Lookup the definition for the specified id, which is constructed as &quot; uri#id &quot; or as separate $uri and $id.</dd> 
<dt>$obj-&gt;<b>findSgMembers</b>($class, $type)</dt> 
<dd>Lookup the substitutionGroup alternatives for a specific element, which is an $type (element full name) of form &quot; {uri}name &quot; or as separate URI and NAME. Returned is an ARRAY of HASHes, each describing one type (as returned by <b>find()</b>)</dd> 
<dt>$obj-&gt;<b>findTypeExtensions</b>($type)</dt> 
<dd>This method can be quite expensive, with large and nested schemas.</dd> 
<dt>$obj-&gt;<b>importIndex</b>(%options)</dt> 
<dd>[1.41] Returns a HASH with namespaces which are declared in all currently known schema's, pointing to ARRAYs of the locations where the import should come from. <p>In reality, the locations mentioned are often wrong. But when you think you want to load all schema's dynamically at start-up (no, you do not want it but it is a SOAP paradigma) then you get that info easily with this method.</p> </dd> 
<dt>$obj-&gt;<b>list</b>()</dt> 
<dd>Returns the list of name-space URIs defined.</dd> 
<dt>$obj-&gt;<b>namespace</b>($uri)</dt> 
<dd>Returns a list of XML::Compile::Schema::Instance objects which have the $uri as target namespace.</dd> 
<dt>$obj-&gt;<b>printIndex</b>( [$fh], %options )</dt> 
<dd>Show all definitions from all namespaces, for debugging purposes, by default the selected. Additional %options are passed to <b>XML::Compile::Schema::Instance::printIndex()</b>.  <pre> -Option      --Default
  include_used  &lt;true&gt;
  namespace     &lt;ALL&gt;
    </pre> </dd>
</dl> <dl> 
<dt>include_used =&gt; BOOLEAN</dt> 
<dd>Show also the index from all the schema objects which are defined to be usable as well; which were included via <b>use()</b>.</dd> 
<dt>namespace =&gt; URI|ARRAY-of-URI</dt> 
<dd>Show only information about the indicate namespaces.</dd>
</dl> <p>example:</p>

<pre> my $nss = $schema-&gt;namespaces;
 $nss-&gt;printIndex(\*MYFILE);
 $nss-&gt;printIndex(namespace =&gt; &quot;my namespace&quot;);
 # types defined in the wsdl schema
 use XML::Compile::SOAP::Util qw/WSDL11/;
 $nss-&gt;printIndex(\*STDERR, namespace =&gt; WSDL11);
</pre> <dl> 
<dt>$obj-&gt;<b>schemas</b>($uri)</dt> 
<dd>We need the name-space; when it is lacking then import must help, but that must be called explicitly.</dd> 
<dt>$obj-&gt;<b>use</b>($object)</dt> 
<dd>Use any other XML::Compile::Schema extension as fallback, if the <b>find()</b> does not succeed for the current object. Searches for definitions do not recurse into the used object. <p>Returns the list of all used OBJECTS. This method implements <b>XML::Compile::Schema::useSchema()</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
