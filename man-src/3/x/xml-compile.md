---
title: "XML::Compile(3)"
name: "xml-compile"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile/"
description: "XML::Compile – Compilation based XML processing"
---

<p>XML::Compile – Compilation based XML processing</p> <h2>INHERITANCE</h2>
<pre> XML::Compile is extended by
   XML::Compile::Schema
</pre> <h2>SYNOPSIS</h2>
<pre><code> # See XML::Compile::Schema / ::WSDL / ::SOAP11 etc</code></pre><h2>DESCRIPTION</h2>
<p>Many (professional) applications process XML messages based on a formal specification, expressed in XML Schemas. XML::Compile translates between XML and Perl with the help of such schemas. Your Perl program only handles a tree of nested HASHes and ARRAYs, and does not need to understand namespaces and other general XML and schema nastiness.</p>
<p>Three serious WARNINGS:</p>
<ul> <li>The focus is on <b>data-centric XML</b>, which means that mixed elements are not handler automatically: you need to work with XML::LibXML nodes yourself, on these spots.</li> <li>The <b>data is not strictly validated</b>, still a large number of compile-time errors can be reported. Values are checked quite thoroughly. Structure as well.</li> <li>Imports and includes, as used in the schemas, are NOT performed automatically. Schema's and such are NOT collected from internet dynamically; you have to call <b>XML::Compile::Schema::importDefinitions()</b> explicitly with filenames of locally stored copies. Includes do only work if they have a targetNamespace defined, which is the same as that of the schema it is included into.</li>
</ul> <h2>METHODS</h2>
<p>Methods found in this manual page are shared by the end-user modules, and should not be used directly: objects of type &quot;XML::Compile&quot; do not exist!</p> <h3>Constructors</h3>
<p>These constructors are base class methods to be extended, and therefore should not be accessed directly.</p>
<dl> 
<dt>XML::Compile-&gt;<b>new</b>( [$xmldata], %options )</dt> 
<dd>The $xmldata is a source of XML. See <b>dataToXML()</b> for valid ways, for example as filename, string or &quot;undef&quot;. <p>If you have compiled all readers and writers you need, you may simply terminate the compiler object: that will clean-up (most of) the XML::LibXML objects.</p>  <pre> -Option        --Default
  parser_options  &lt;many&gt;
  schema_dirs     undef
    </pre> </dd>
</dl> <dl> 
<dt>parser_options =&gt; HASH|ARRAY</dt> 
<dd>See XML::LibXML::Parser for a list of available options which can be used to create an XML parser (the new method). The default will set you in a secure mode. See <b>initParser()</b>.</dd> 
<dt>schema_dirs =&gt; $directory|ARRAY-OF-directories</dt> 
<dd>Where to find schema's. This can be specified with the environment variable &quot;SCHEMA_DIRECTORIES&quot; or with this option. See <b>addSchemaDirs()</b> for a detailed explanation.</dd>
</dl> <p>example:</p>

<pre>  my $xml = XML::Compile-&gt;new(parser_options =&gt; { huge =&gt; 1 });
</pre> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
 
<dt>XML::Compile-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
<dd>Each time this method is called, the specified @directories will be added in front of the list of already known schema directories. Initially, the value of the environment variable &quot;SCHEMA_DIRECTORIES&quot; is added (therefore tried as last resort). The constructor option &quot;schema_dirs&quot; is a little more favorite. <p>Values which are &quot;undef&quot; are skipped. ARRAYs are flattened. Arguments are split at colons (on UNIX) or semi-colons (windows) after flattening. The list of directories is returned, in all but VOID context.</p> <p>When a &quot;.pm&quot; package $filename is given, then the directory to be used is calculated from it (platform independently). So, &quot;something/XML/Compile.pm&quot; becomes &quot;something/XML/Compile/xsd/&quot;. This way, modules can simply add their definitions via &quot;XML::Compile-&gt;addSchemaDirs(__FILE__)&quot; in a BEGIN block or in main. ExtUtils::MakeMaker will install everything what is found in the &quot;lib/&quot; tree, so also your xsd files. Probably, you also want to use <b>knownNamespace()</b>.</p> <p>example: adding xsd's from your own distribution</p>  <pre>  # file xxxxx/lib/My/Package.pm
  package My::Package;
  use XML::Compile;
  XML::Compile-&gt;addSchemaDirs(__FILE__);
  # now xxxxx/lib/My/Package/xsd/ is also in the search path
  use constant MYNS =&gt; 'http://my-namespace-uri';
  XML::Compile-&gt;knownNamespace(&amp;MYNS =&gt; 'my-schema-file.xsd');
  $schemas-&gt;importDefinitions(MYNS);
    </pre> </dd>
</dl> <h3>Compilers</h3>
<dl> 
<dt>$obj-&gt;<b>dataToXML</b>($node|REF-XML|XML-STRING|$filename|$fh|$known)</dt> 
 
<dt>XML::Compile-&gt;<b>dataToXML</b>($node|REF-XML|XML-STRING|$filename|$fh|$known)</dt> 
<dd>Collect $xml data, from a wide variety of sources. In SCALAR context, an XML::LibXML::Element or XML::LibXML::Document is returned. In LIST context, pairs of additional information follow the scalar result. <p>When a ready XML::LibXML::Node (::Element or ::Document) $node is provided, it is returned immediately and unchanged. A SCALAR reference is interpreted as reference to $xml as plain text ($xml texts can be large, and you can improve performance by passing it around by reference instead of copy). Any value which starts with blanks followed by a '&lt;' is interpreted as $xml text.</p> <p>You may also specify a pre-defined <i>known</i> name-space URI. A set of definition files is included in the distribution, and installed somewhere when this all gets installed. Either define an environment variable named SCHEMA_LOCATION or use new(schema_dirs) (option available to all end-user objects) to inform the library where to find these files.</p> <p>According the XML::LibXML::Parser manual page, passing a $fh is much slower than pasing a $filename. However, it may be needed to open a file with an explicit character-set.</p> <p>example:</p>  <pre>  my $xml = $schema-&gt;dataToXML('/etc/config.xml');
  my ($xml, %details) = $schema-&gt;dataToXML($something);
  my $xml = XML::Compile-&gt;dataToXML('/etc/config.xml');
    </pre> </dd> 
<dt>$obj-&gt;<b>initParser</b>(%options)</dt> 
 
<dt>XML::Compile-&gt;<b>initParser</b>(%options)</dt> 
<dd>Create a new parser, an XML::LibXML::Parser object. By default, the parsing is set in a safe mode, avoiding exploits. You may explicitly overrule it, especially if you need to process entities.</dd>
</dl> <h3>Administration</h3>
<dl> 
<dt>$obj-&gt;<b>findSchemaFile</b>($filename)</dt> 
 
<dt>XML::Compile-&gt;<b>findSchemaFile</b>($filename)</dt> 
<dd>Runs through all defined schema directories (see <b>addSchemaDirs()</b>) in search of the specified $filename. When the $filename is absolute, that will be used, and no search is needed. An &quot;undef&quot; is returned when the file is not found, otherwise a full path to the file is returned to the caller. <p>Although the file may be found, it still could be unreadible.</p> </dd> 
<dt>$obj-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
 
<dt>XML::Compile-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
<dd>If used with only one $ns, it returns the filename in the distribution (not the full path) which contains the definition. <p>When PAIRS of $ns-FILENAME are given, then those get defined. This is typically called during the initiation of modules, like XML::Compile::WSDL11 and XML::Compile::SOAP. The definitions are global: not related to specific instances.</p> <p>The FILENAMES are relative to the directories as specified with some <b>addSchemaDirs()</b> call.</p> </dd> 
<dt>$obj-&gt;<b>walkTree</b>($node, CODE)</dt> 
<dd>Walks the whole tree from $node downwards, calling the CODE reference for each $node found. When that routine returns false, the child nodes will be skipped.</dd>
</dl> <h2>DETAILS</h2> <h3>Distribution collection overview</h3>
<p>For end-users, the following packages are of interest (the other are support packages):</p>
<ul> <li>XML::Compile::Schema <p>Interpret schema elements and types: create processors for XML messages.</p> </li> <li>XML::Compile::Cache <p>Helps you administer compiled readers and writers, especially useful it there are a lot of them. Extends XML::Compile::Schema.</p> </li> <li>XML::Compile::SOAP <p>Implements the SOAP 1.1 protocol. client side.</p> </li> <li>XML::Compile::SOAP12 <p>Implements the SOAP 1.2 protocol.</p> </li> <li>XML::Compile::WSDL11 <p>Use SOAP with a WSDL version 1.1 communication specification file.</p> </li> <li>XML::Compile::SOAP::Daemon <p>Create a SOAP daemon, directly from a WSDL file.</p> </li> <li>XML::Compile::Tester <p>Helps you write regression tests.</p> </li> <li>XML::Rewrite <p>Clean-up XML structures: beautify, simplify, extract.</p> </li> <li>XML::Compile::Dumper <p>Enables you to save pre-compiled XML handlers, the results of any &quot;compileClient&quot;. However, this results in huge files, so this may not be worth the effort.</p> </li>
</ul> <h3>Comparison</h3>
<p>Where other Perl modules (like SOAP::WSDL) help you using these schemas (often with a lot of run-time XPath searches), XML::Compile takes a different approach: instead of run-time processing of the specification, it will first compile the expected structure into a pure Perl CODE reference, and then use that to process the data as often as needed.</p>
<p>There are many Perl modules with the same intention as this one: translate between XML and nested hashes. However, there are a few serious differences: because the schema is used here (and not by the other modules), we can validate the data. XML requires validation but quite a number of modules simply ignore that.</p>
<p>Next to this, data-types are formatted and processed correctly; for instance, the specification prescribes that the &quot;Integer&quot; data-type must accept values of at least 18 digits... not fitting in Perl's idea of longs.</p>
<p>XML::Compile also supports all more complex data-types like &quot;list&quot;, &quot;union&quot;, &quot;substitutionGroup&quot; (unions on complex type level), and even the nasty &quot;any&quot; and &quot;anyAttribute&quot;, which is rarely the case for the other modules.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
