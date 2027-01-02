---
title: "XML::Compile::FAQ(3)"
name: "xml-compile-faq"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-faq/"
description: "XML::Compile::FAQ – frequently asked questions"
---

<p>XML::Compile::FAQ – frequently asked questions</p> <h2>DESCRIPTION</h2>
<p>On this page, a wild collection of questions are answered. If you have contributions either in question or as answer, then please contribute via the mailinglist.</p>
<p>See also XML::Compile::SOAP::FAQ.</p> <h3>The data structure</h3>
<p><i>what do the cho_, seq_ and all_ start of labels mean?</i></p>
<p>X::C tries to give you a simple data-structure in Perl, however XML does not always map directly only that. One such situation is where you have blocks within a list of elements. In such case, the block gets a name which is composed by the type of block and the first element in the block. You will encounter these names in some error messages and when these block have a maxOccurs larger than 1.</p>
<p>Example. The name &quot;cho_tic&quot; is used to represent the following nameless choice block:</p>

<pre>  &lt;choice&gt;
    &lt;element name=&quot;tic&quot; /&gt;
    &lt;element name=&quot;tac&quot; /&gt;
    &lt;element name=&quot;toe&quot; /&gt;
  &lt;/choice&gt;
</pre>
<p><i>localName collission</i></p>
<p>In the default behavior, only the &quot;local&quot; names of the XML elements are used in the Perl structure. However, it is very well possible that the same name appears in more than on XML name-space, used within the same data structure. So see this often with substitutionGroups.</p>
<p>When collissions happen, you have to switch to use &quot;key_rewrite =&gt; 'PREFIXED'&quot; in the compile rules. All keys will now get rewritten: the name-space prefix will be prepended. The prefixes are defined by the mapping table provided with the &quot;prefixes&quot; option or by default from the XML schemas.</p>
<p>See &quot;Key rewrite&quot; in XML::Compile::Schema for the full list of options.</p>
<p><i>Overruling produced structures (writer)</i></p>
<p>You may encounter broken servers. Actually, I have seen even expensive server implementations and professional high-profile services which do not follow the rules...</p>
<p>On any location in the data structure you provide, you can give a value but also a fully prepared XML::LibXML node. For instance</p>

<pre>   my $doc  = XML::LibXML::Document-&gt;new('1.1', 'UTF-8');
   my $node = $doc-&gt;createElement('field);
   $node-&gt;appendText(42);
   my $xml  = $schema-&gt;writer($type)-&gt;($doc, { field =&gt; $node });
   $doc-&gt;setDocumentElement($xml);
   
   print $xml-&gt;toString(1);   # perl string
   print $doc-&gt;toString(1);   # bytes
</pre>
<p>You will probably need more than one attempt to produce the correct output... Only use this when you are sure that the receiving party is broken.</p>
<p><i>Producing CDATA blocks (writer)</i></p>
<p>To get CDATA blocks, the solution is very close to the example in the previous section:</p>

<pre>   my $doc   = XML::LibXML::Document-&gt;new('1.1', 'UTF-8');
   my $cdata = $doc-&gt;createCDATASection($content);
   my $xml   = $schema-&gt;writer($type)-&gt;($doc, { field =&gt; $cdata });
   $doc-&gt;setDocumentElement($xml);
</pre>
<p>The &quot;$content&quot; is a Perl string, which means that it needs to be utf8 when it is utf8. For instance:</p>

<pre>   use File::Slurp::Tiny;
   my $content = read_file $filename, binmode =&gt; 'utf8';
   my $cdata   = $doc-&gt;createCDATASection($content);
</pre>
<p>When using SOAP (with or without WSDL) you need to do something like this:</p>

<pre>   use XML::LibXML;   # for ::Document
   my $wsdl     = ...usual...
   my $doc      = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
   my %data     = (
      _doc     =&gt; $doc,
      password =&gt; $doc-&gt;createCDATASection($password),
   );
   $wsdl-&gt;call(Login =&gt; \%data);
</pre>
<p>The XML which is sent is usually created inside the client library, but you need to create the CDATA block inside the same document structure. But the &quot;_doc&quot; provides a way to use your own document object. Do not reuse it over multiple calls!</p> <h3>Schemas</h3>
<p>Be aware that the &quot;2001&quot; schema specification is continuously under development. So, the namespace has not been changed over time, but the content has.</p>
<p><i>qualified elements</i></p>
<p>One of the more noticeable problems with schemas is the specification of the namespaces to be used for the schema. In older schema's, like many important protocols, there was no way to specify whether elements should be used qualified or not. Some schema's lack the target namespace declaration. Those fields did not exist in earlier versions of the &quot;2001&quot; spec; it was defined in the documentation.</p>
<p>So, what you may encounter is something like:</p>

<pre>  &lt;schema xmlns=&quot;http://www.w3.org/2001/XMLSchema&quot;&gt;
</pre>
<p>where (in the current syntax) it should have been</p>

<pre>  &lt;schema xmlns=&quot;http://www.w3.org/2001/XMLSchema&quot;
    targetNamespace=&quot;http://my-namespace&quot;
    elementFormDefault=&quot;qualified&quot;
    attributeFormDefault=&quot;unqualified&quot;&gt;
</pre>
<p>The default for &quot;targetNamespace&quot; is &quot;namespace-less&quot;. The *FormDefault defaults are &quot;unqualified&quot;, which is a pity: most schemas will use qualified elements.</p>
<p>Of course, you can add these fields to the schema file, but that violates the intergrity of that external resource. Therefore, use options:</p>

<pre>  my $schema = XML::Compile::Schema-&gt;new;
  $schema-&gt;importDefinitions(&quot;schema.xsd&quot;
     , target_namespace     =&gt; 'http://my-namespace'
     , element_form_default =&gt; 'qualified'
     );
</pre>
<p>You may also provide all these options with new() directly.</p>

<pre>  my $schema = XML::Compile::Schema-&gt;new(&quot;schema.xsd&quot;
     , target_namespace     =&gt; 'http://my-namespace'
     , element_form_default =&gt; 'qualified'
     );
</pre>
<p>If you use the XML::Compile::Cache object, which extends ::Schema, then you have a nice &quot;printIndex&quot; method which shows you what has been read.</p>
<p><i>schema location</i></p>
<p>The official idea about the use of schema's, is that you get the latest version of them on the moment you start the application. There are two major problems with that:</p>
<dl> 
<dt>. you may not have (a working) internet connection on that moment</dt> 
 
<dt>. remote changes in the spec may break your application unexpectedly</dt> 

</dl>
<p>In general, IMO as author of the XML::Compile suite, you should <b>never</b> want this dynamic, unpredictable behavior!</p>
<p>Besides, the content of the &quot;schemaLocation&quot; attribute to &quot;import&quot;, &quot;include&quot; and &quot;schema&quot; elements are usually broken, missing and/or flawed. You can better do it by hand.</p>
<p>Collect the schema's you need in a directory. The name of the schema file does not need to means anything useful. Then, add the location where the schema's are found:</p>

<pre>   my $schema = XML::Compile::Cache-&gt;new;
   $schema-&gt;addSchemaDirs($my_schema_dir);
</pre>
<p>Add the mapping from namespaces to filenames (you may provide an ARRAY of names or use the same namespace multiple times). It is useful to have a constant defined for your namespace.</p>

<pre>   use constant MY_NS =&gt; 'http://very-long';
   $schema-&gt;knownNamespace(&amp;MY_NS =&gt; 'schemafile.xsd');
   $schema-&gt;importDefinitions(MY_NS, @options);
</pre>
<p>There is also a less clean solution:</p>

<pre>   my $schema = XML::Compile::Cache-&gt;new('schemafile.xsd', @options);
</pre>
<p>When you have many xsd's to include, you may do this:</p>

<pre>   my @xsds = glob &quot;$my_schema_dir/*.xsd&quot;;
   my $schema = XML::Compile::Cache-&gt;new;
   $schema-&gt;knownNamespace(&amp;MY_NS =&gt; \@xsds);
   $schema-&gt;importDefinitions(MY_NS, @options);
</pre>
<p>or</p>

<pre>   my $schema = XML::Compile::Cache-&gt;new(\@xsds, @options);
</pre>
<p><i>fixing schemas</i></p>
<p>Many schema's are broken. XML::Compile is not a good tool to figure-out what is wrong with the schema. Have you tried &quot;xmllint&quot;? Sometimes, you get sufficient help adding to the top of your script:</p>

<pre>   use Log::Report mode =&gt; 'DEBUG';
</pre>
<p>When you know what is wrong, you can overrule parts of the schema by redefining elements; simply: the last definition for an element wins. For instance:</p>

<pre>   $schema-&gt;importDefinition(&lt;&lt;'_PATCH');
   &lt;schema ....&gt;
     &lt;element name=&quot;has_bug&quot;&gt;
        ...
     &lt;/element&gt;
   _PATCH
</pre>
<p>Of course, you can also use an external file for this.</p>
<p><i>Example</i></p>
<p>This is a piece of code actually used. It shows various complications when an external schema is &quot;loaded&quot; &quot;dynamically&quot; into another schema.</p>

<pre>  # In the top of your script
  my $schema_dir = '/usr/share/schemas';
  my $xyz_ns     = 'http://www.xyzeorder.com/workflow';
  my $xyz_xsd    = 'xyzSchema.xsd';
  # In the main part of your script
  my $schema     = XML::Compile::Cache-&gt;new(....);
  $schema-&gt;addSchemaDirs($schema_dir);
  $schema-&gt;importDefinitions($xyz_xsd, target_namespace =&gt; $xyz_ns);
  $schema-&gt;addPrefixes(xyz =&gt; $xyz_ns);
  $schema-&gt;addKeyRewrite('PREFIXED(xyz)');
</pre>
<p>The schema &quot;forgets&quot; to mention its &quot;targetNamespace&quot;, so it is overruled. The ::Cache extension handles prefixes much nicer than the ::Schema base object. So, with reading/writing the hash keys which relate to the elements in this schema will have &quot;xyz_&quot; as prefix for clarity.</p> <h3>Processing</h3>
<p><i>my data is not recognized</i></p>
<p>You do specify the data in your structure, but it seems not to be recognized. See &quot;wrong error message&quot;</p>
<p><i>wrong error message</i></p>
<p>You may get an error message about a &quot;missing data item&quot; on a higher structural level than where the problem actually is. This especially happens with unions and substitutionGroups. The problem is cause by the fact that on a certain structural level, multiple alternatives may appear which only differ many levels deep in structure. X::C needs to scan all the alternatives, and when all fail it does not know which of the alternatives was &quot;the best&quot; alternative.</p>
<p>Try turning on debugging with:</p>

<pre>  use Log::Report  mode =&gt; &quot;DEBUG&quot;;
</pre> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
