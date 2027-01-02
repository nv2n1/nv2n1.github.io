---
title: "XML::Compile::Cache(3)"
name: "xml-compile-cache"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-cache/"
description: "XML::Compile::Cache – Cache compiled XML translators"
---

<p>XML::Compile::Cache – Cache compiled XML translators</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Cache
   is a XML::Compile::Schema
   is a XML::Compile
</pre> <h2>SYNOPSIS</h2>
<pre><code> my $cache = XML::Compile::Cache-&gt;new(...);
 $cache-&gt;declare('READER',  $type,  @options);
 $cache-&gt;declare(RW     =&gt; \@types, @options);
 $cache-&gt;declare(WRITER =&gt;  $type, \@options);
 $cache-&gt;compileAll;
 $cache-&gt;compileAll('RW');
 # get the cached code ref for the reader
 my $reader = $cache-&gt;reader($type, @opts);
 use Data::Dumper;
 print Dumper $reader-&gt;($xml);
 # get the cached code ref for the writer, and use it
 my $doc = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
 my $xml = $cache-&gt;writer($type)-&gt;($doc, $perl);
 print $xml-&gt;toString(1);
 # use the base-class uncached, the XML::Compile::Schema
 my $do = $cache-&gt;compile(READER =&gt; $type, @opts);</code></pre><h2>DESCRIPTION</h2>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::Schema.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::Schema.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile::Schema.</p>
<dl> 
<dt>XML::Compile::Cache-&gt;<b>new</b>( [$xml], %options )</dt> 
<dd> <pre> -Option            --Defined in          --Default
  allow_undeclared                          &lt;false&gt;
  any_element                               'ATTEMPT'
  block_namespace     XML::Compile::Schema  []
  hook                XML::Compile::Schema  undef
  hooks               XML::Compile::Schema  []
  ignore_unused_tags  XML::Compile::Schema  &lt;false&gt;
  key_rewrite         XML::Compile::Schema  []
  opts_readers                              []
  opts_rw                                   []
  opts_writers                              []
  parser_options      XML::Compile          &lt;many&gt;
  prefixes                                  &lt;smart&gt;
  schema_dirs         XML::Compile          undef
  typemap                                   {}
  xsi_type                                  {}
    </pre> </dd>
</dl> <dl> 
<dt>allow_undeclared =&gt; BOOLEAN</dt> 
<dd>When true, you may call the reader or writer with types which were not registered with <b>declare()</b>. In that case, the reader or writer may also get options passed for the compiler, as long as they are consistent over each use of the type.</dd> 
<dt>any_element =&gt; CODE|'TAKE_ALL'|'SKIP_ALL'|'ATTEMPT'|'SLOPPY'</dt> 
<dd>See <b>anyElement()</b>. <p>[1.02] the default is to ATTEMPT compiling any handlers automatically. Before version 1.02, the default was to SKIP_ALL elements which would match the occurs and namespace restrictions of the any specification. However, that fails for reperative blocks (for instance, it fails for an choice which may occur unbounded times)</p> </dd> 
<dt>block_namespace =&gt; NAMESPACE|TYPE|HASH|CODE|ARRAY</dt> 
 
<dt>hook =&gt; $hook|ARRAY</dt> 
 
<dt>hooks =&gt; ARRAY</dt> 
 
<dt>ignore_unused_tags =&gt; BOOLEAN|REGEXP</dt> 
 
<dt>key_rewrite =&gt; HASH|CODE|ARRAY</dt> 
 
<dt>opts_readers =&gt; HASH|ARRAY-of-PAIRS</dt> 
 
<dt>opts_rw =&gt; HASH|ARRAY-of-PAIRS</dt> 
<dd>Options added to both READERs and WRITERS. Options which are passed with <b>declare()</b> and &quot;opts_readers&quot; or &quot;opts_writers&quot; will overrule these. See <b>addCompileOptions()</b>.</dd> 
<dt>opts_writers =&gt; HASH|ARRAY-of-PAIRS</dt> 
 
<dt>parser_options =&gt; HASH|ARRAY</dt> 
 
<dt>prefixes =&gt; HASH|ARRAY-of-PAIRS</dt> 
<dd>Define prefix name to name-space mappings. Passed to compile(prefixes) for each reader and writer, but also used to permit <b>findName()</b> to accept types which use a prefix. <p>Specify an ARRAY of (prefix, name-space) pairs, or a HASH which maps name-spaces to prefixes (HASH order is reversed from ARRAY order!) When you wish to collect the results, like usage counts, of the translation processing, you will need to specify a HASH.</p>  <pre> prefixes =&gt; [ mine =&gt; $myns, your =&gt; $yourns ]
 prefixes =&gt; { $myns =&gt; 'mine', $yourns =&gt; 'your' }
 # the previous is short for:
 prefixes =&gt; { $myns =&gt; [ uri =&gt; $myns, prefix =&gt; 'mine', used =&gt; 0 ]
             , $yourns =&gt; [ uri =&gt; $yourns, prefix =&gt; 'your', ...] }
    </pre> </dd> 
<dt>schema_dirs =&gt; $directory|ARRAY-OF-directories</dt> 
 
<dt>typemap =&gt; HASH|ARRAY</dt> 
 
<dt>xsi_type =&gt; HASH|ARRAY</dt> 

</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in XML::Compile::Schema.</p>
<dl> 
<dt>$obj-&gt;<b>addHook</b>($hook|LIST|undef)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addHooks</b>( $hook, [$hook, ...] )</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addKeyRewrite</b>($predef|CODE|HASH, ...)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
 
<dt>XML::Compile::Cache-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>addSchemas</b>($xml, %options)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addTypemap</b>(PAIR)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addTypemaps</b>(PAIRS)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>addXsiType</b>( [HASH|ARRAY|LIST] )</dt> 
<dd>[1.01] add global xsi_type declarations. Returns the xsiType set. The ARRAY or LIST contains pairs, just like the HASH. <p>The value component can be 'AUTO' to automatically detect the &quot;xsi:type&quot; extensions. This does only work for complex types.</p> </dd> 
<dt>$obj-&gt;<b>allowUndeclared</b>( [BOOLEAN] )</dt> 
<dd>Whether it is permitted to create readers and writers which are not declared cleanly.</dd> 
<dt>$obj-&gt;<b>anyElement</b>('ATTEMPT'|'SLOPPY'|'SKIP_ALL'|'TAKE_ALL'|CODE)</dt> 
<dd>[as method since 0.99] How to process ANY elements, see also new(any_element). <p>Reader: &quot;ATTEMPT&quot; will convert all any elements, applying the reader for each element found. When an element is not found in a schema, it will be included as XML::LibXML::Element node.</p> <p>[0.93] Reader: With &quot;SLOPPY&quot;, first automatic typed conversion is attempted. But is the type is not known, <b>XML::LibXML::Simple::XMLin()</b> is called to the resque.</p> </dd> 
<dt>$obj-&gt;<b>blockNamespace</b>($ns|$type|HASH|CODE|ARRAY)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>hooks</b>( [&lt;'READER'|'WRITER'&gt;] )</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>typemap</b>( [HASH|ARRAY|PAIRS] )</dt> 
<dd>[0.98] Add global knowledge on typemaps. Returns the typemap.</dd> 
<dt>$obj-&gt;<b>useSchema</b>( $schema, [$schema, ...] )</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Schema</dd>
</dl> <h3>Prefix management</h3>
<p>The cache layer on top of XML::Compile::Schema adds smart use of prefixes. Of course, smartness comes with a small performance cost, but the code gets much cleaner.</p>
<dl> 
<dt>$obj-&gt;<b>addNicePrefix</b>(BASE, NAMESPACE)</dt> 
<dd>[1.03] Register NAMESPACE -if not yet defined- with prefix name BASE. When that prefix name is already in use for some other namespace, BASE followed by a number are attempted (starting with 01). The prefix is returned. <p>When the BASE already ends on a number, that number will get counted.</p> <p>example:</p>  <pre>  my $prefix = $schema-&gt;addNicePrefix('call', $myns);
  # $prefix now can be call, call01, call02 etc
    </pre> </dd> 
<dt>$obj-&gt;<b>addPrefixes</b>( [PAIRS|ARRAY|HASH] )</dt> 
<dd>The X::C logic does auto-detect prefix/namespaces combinations from the XML, but does not search extensively for namespace declarations. Also, sometimes the same namespace is used with different prefixes. Sometimes, the same prefix is used for different namesapces. To complete the list, or control the actual prefix being used, you explicitly declare combinations. <p>The <b>best way</b> to add prefixes is via new(prefixes), which will give your names preference over the names found in the schema's which get loaded. For instance, use &quot;::WSDL-&gt;new(prefixes =&gt; [ $prefix =&gt; $ns ]&quot;</p> <p>[0.995] Returns the HASH with prefix to name-space translations. You should not modify the returned HASH: new PAIRS of prefix to namespace relations can be passed as arguments.</p> <p>[0.14] If a name-space appears for the second time, then the new prefix will be recognized by <b>findName()</b>, but not used in the output. When the prefix already exists for a different namespace, then an error will be casted.</p> <p>[0.90] You may also provide an ARRAY of pairs or a HASH.</p> </dd> 
<dt>$obj-&gt;<b>learnPrefixes</b>($node)</dt> 
<dd>[0.993] Take all the prefixes defined in the $node, and XML::LibXML::Element. This is not recursive: only on those defined at the top $node.</dd> 
<dt>$obj-&gt;<b>prefix</b>($prefix)</dt> 
<dd>Lookup a prefix definition. This returns a HASH with namespace info.</dd> 
<dt>$obj-&gt;<b>prefixFor</b>($uri)</dt> 
<dd>Lookup the preferred prefix for the $uri.</dd> 
<dt>$obj-&gt;<b>prefixed</b>( $type|&lt;$ns,$local&gt; )</dt> 
<dd>Translate the fully qualified $type into a prefixed version. Will produce undef if the namespace is unknown. <p>[0.993] When your $type is not in packed form, you can specify a namespace and $local type name as separate arguments.</p> <p>example:</p>  <pre>   print $schema-&gt;prefixed($type) || $type;
   print $schema-&gt;prefixed($ns, $local);
    </pre> </dd> 
<dt>$obj-&gt;<b>prefixes</b>( [$params] )</dt> 
<dd>Return prefixes table. The $params are deprecated since [0.995], see <b>addPrefixes()</b>.</dd>
</dl> <h3>Compilers</h3>
<p>The name of this module refers to its power to administer compiled XML encoders (writers) and decoders (readers). This means that your program only need to pass on a ::Cache object (for instance a XML::Compile::WSDL11, not a CODE reference for each compiled translator.</p>
<p>Extends &quot;Compilers&quot; in XML::Compile::Schema.</p>
<dl> 
<dt>$obj-&gt;<b>addCompileOptions</b>( ['READERS'|'WRITERS'|'RW'], %options )</dt> 
<dd>[0.99] You may provide global compile options with new(opts_rw), &quot;opts_readers&quot; and &quot;opts_writers&quot;, but also later using this method.</dd> 
<dt>$obj-&gt;<b>compile</b>( &lt;'READER'|'WRITER'&gt;, $type, %options )</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>compileAll</b>( ['READERS'|'WRITERS'|'RW', [$ns]] )</dt> 
<dd>Compile all the declared readers and writers with the default 'RW'). You may also select to pre-compile only the READERS or only the WRITERS. The selection can be limited further by specifying a $ns. <p>By default, the processors are only compiled when used. This method is especially useful in a <b>daemon process</b>, where preparations can take as much time as they want to... and running should be as fast as possible.</p> </dd> 
<dt>$obj-&gt;<b>compileType</b>( &lt;'READER'|'WRITER'&gt;, $type, %options )</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>dataToXML</b>( $node|REF-XML|XML-STRING|$filename|$fh|$known )</dt> 
 
<dt>XML::Compile::Cache-&gt;<b>dataToXML</b>( $node|REF-XML|XML-STRING|$filename|$fh|$known )</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>initParser</b>(%options)</dt> 
 
<dt>XML::Compile::Cache-&gt;<b>initParser</b>(%options)</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>reader</b>($type|$name, %options)</dt> 
<dd>Returns the reader CODE for the $type or $name (see <b>findName()</b>). %options are only permitted if new(allow_undeclared) is true, and the same as the previous call to this method. <p>The reader will be compiled the first time that it is used, and that same CODE reference will be returned each next request for the same $type. Call <b>compileAll()</b> to have all readers compiled by force.</p>  <pre> -Option --Default
  is_type  &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>is_type =&gt; BOOLEAN</dt> 
<dd>[1.03] use <b>compileType()</b> with the given element, to replace <b>compile()</b> You probably want an additional &quot;element&quot; parameter.</dd>
</dl> <p>example:</p>

<pre>  my $schema = XML::Compile::Cache-&gt;new(\@xsd,
     prefixes =&gt; [ gml =&gt; $GML_NAMESPACE ] );
  my $data   = $schema-&gt;reader('gml:members')-&gt;($xml);
  my $getmem = $schema-&gt;reader('gml:members');
  my $data   = $getmem-&gt;($xml);
</pre> <dl> 
<dt>$obj-&gt;<b>template</b>( &lt;'XML'|'PERL'|'TREE'&gt;, $element, %options )</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>writer</b>($type|$name)</dt> 
<dd>Returns the writer CODE for the $type or $name (see <b>findName()</b>). OPTIONS are only permitted if new(allow_undeclared) is true, and the same as the previous call to this method. <p>The writer will be compiled the first time that it is used, and that same CODE reference will be returned each next request for the same type.</p>  <pre> -Option --Default
  is_type  &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>is_type =&gt; BOOLEAN</dt> 
<dd>[1.03] use <b>compileType()</b> with the given element, to replace <b>compile()</b> You probably want an additional &quot;element&quot; parameter.</dd>
</dl> <p>example:</p>

<pre>  my $xml = $cache-&gt;writer('gml:members')-&gt;($doc, $data);
  my $doc = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
  my $wr  = $cache-&gt;writer('gml:members');
  my $xml = $wr-&gt;($doc, $data);
  $doc-&gt;setDocumentElement($xml);
  print $doc-&gt;toString(1);
</pre> <h3>Administration</h3>
<p>Extends &quot;Administration&quot; in XML::Compile::Schema.</p>
<dl> 
<dt>$obj-&gt;<b>declare</b>( &lt;'READER'|'WRITER'|'RW'&gt;, &lt;$type|ARRAY&gt;, %options )</dt> 
<dd>Register that the indicated $type (or ARRAY of them) may be used, and needs to be translated with the %options (either specified as ARRAY or PAIRS). Specify whether it may get used as READER, WRITER, or both (RW). If the READER and WRITER need different options, then you need to declare them separately; in that case you cannot use RW. <p>The $type should be understood by <b>findName()</b>, so may be prefixed.</p> <p>example:</p>  <pre>  $cache-&gt;declare(READER =&gt; 'pref:count', sloppy_integers =&gt; 1)
        -&gt;declare(RW     =&gt; '{myns}mylocal');
  $cache-&gt;declare(WRITER =&gt; [ 'xsd:int', '{http://}aap' ]);
    </pre> </dd> 
<dt>$obj-&gt;<b>doesExtend</b>($exttype, $basetype)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>elements</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>findName</b>($name)</dt> 
<dd>Translate the $name specification into a schema defined full type. The $name can be a full type (like '{namespace}localname', usually created with <b>XML::Compile::Util::pack_type()</b>) or a prefixed type (like 'myns:localname', where &quot;myns&quot; is defined via new(prefixes) or <b>prefixes()</b>). <p>When the form is 'myns:' (so without local name), the namespace uri is returned.</p> <p>example: of <b>findName()</b></p>  <pre>  $schema-&gt;addPrefixes(pre =&gt; 'http://namespace');
  my $type = $schema-&gt;findName('pre:name');
  print $type;   # {http://namespace}name
  my $ns   = $schema-&gt;findName('pre:');
  print $ns;     # http://namespace
  my $type = $schema-&gt;findName('{somens}name');
  print $type;   # {somens}name    [a no-op]
    </pre> </dd> 
<dt>$obj-&gt;<b>findSchemaFile</b>($filename)</dt> 
 
<dt>XML::Compile::Cache-&gt;<b>findSchemaFile</b>($filename)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>importDefinitions</b>($xmldata, %options)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
 
<dt>XML::Compile::Cache-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>namespaces</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>printIndex</b>( [$fh], %options )</dt> 
<dd> <pre> -Option       --Default
  show_declared  &lt;true&gt;
    </pre> </dd>
</dl> <dl> 
<dt>show_declared =&gt; BOOLEAN</dt> 
<dd>Add an indicator to each line, about whether readers and writers are declare for the type. Declared readers and writers will show flags &quot;r&quot; and &quot;w&quot; respectively. Compiled readers and writers carry a &quot;R&quot; and/or &quot;W&quot;.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>types</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile::Schema</dd> 
<dt>$obj-&gt;<b>walkTree</b>($node, CODE)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::Schema.</p> <h2>DESCRIPTIONS</h2>
<p>&quot;XML::Compile::Cache&quot; is the smart brother of XML::Compile::Schema; it keeps track of your compiled readers and writers, and also helps you administer the parameters to handle compilation. Besides, it lat you use easy prefixes instead of full namespaces.</p>
<p>With <b>XML::Compile::Schema::compile()</b> (defined in the SUPER class of this module) you can construct translators from XML to Perl and back. These translators are code references, which are &quot;expensive&quot; to create, but &quot;cheap&quot; in use; call them as often as you want. This module helps you administer them.</p>
<p>When the schemas grow larger, it gets harder to see which code reference have already be created and which not. And, these code references need compile options which you do not want to distribute over your whole program. Finally, in a daemon application, you do not want to create the translators when used (which can be in every client again), but once during the initiation of the daemon.</p>
<p>One of the most important contributions to the compile management, is the addition of smart prefix handling. This means that you can use prefixed names in stead of full types, often created with <b>XML::Compile::Util::pack_type()</b>.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-Cache distribution version 1.06, built on March 04, 2018. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2008-2018 by [Mark Overmeer]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
