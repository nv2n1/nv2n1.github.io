---
title: "XML::Compile::Schema(3)"
name: "xml-compile-schema"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema/"
description: "XML::Compile::Schema – Compile a schema into CODE"
---

<p>XML::Compile::Schema – Compile a schema into CODE</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Schema
   is a XML::Compile
 XML::Compile::Schema is extended by
   XML::Compile::Cache
</pre> <h2>SYNOPSIS</h2>
<pre><code> # compile tree yourself
 my $parser = XML::LibXML-&gt;new;
 my $tree   = $parser-&gt;parse...(...);
 my $schema = XML::Compile::Schema-&gt;new($tree);
 # get schema from string
 my $schema = XML::Compile::Schema-&gt;new($xml_string);
 # get schema from file (most used)
 my $schema = XML::Compile::Schema-&gt;new($filename);
 my $schema = XML::Compile::Schema-&gt;new([glob "*.xsd"]);
 # the "::Cache" extension has more power
 my $schema = XML::Compile::Cache-&gt;new(\@xsdfiles);
 # adding more schemas, from parsed XML
 $schema-&gt;addSchemas($tree);
 # adding more schemas from files
 # three times the same: well-known url, filename in schemadir, url
 # Just as example: usually not needed.
 $schema-&gt;importDefinitions('http://www.w3.org/2001/XMLSchema');
 $schema-&gt;importDefinitions('2001-XMLSchema.xsd');
 $schema-&gt;importDefinitions(SCHEMA2001);  # from ::Util
 # alternatively
 my @specs  = ('one.xsd', 'two.xsd', $schema_as_string);
 my $schema = XML::Compile::Schema-&gt;new(\@specs); # ARRAY!
 # see what types are defined
 $schema-&gt;printIndex;
 # create and use a reader
 use XML::Compile::Util qw/pack_type/;
 my $elem   = pack_type 'my-namespace', 'my-local-name';
                # $elem eq "{my-namespace}my-local-name"
 my $read   = $schema-&gt;compile(READER =&gt; $elem);
 my $data   = $read-&gt;($xmlnode);
 my $data   = $read-&gt;("filename.xml");
 
 # when you do not know the element type beforehand
 use XML::Compile::Util qw/type_of_node/;
 my $elem   = type_of_node $xml-&gt;documentElement;
 my $reader = $reader_cache{$type}               # either exists
          ||= $schema-&gt;compile(READER =&gt; $elem); #   or create
 my $data   = $reader-&gt;($xmlmsg);
 
 # create and use a writer
 my $doc    = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
 my $write  = $schema-&gt;compile(WRITER =&gt; '{myns}mytype');
 my $xml    = $write-&gt;($doc, $hash);
 $doc-&gt;setDocumentElement($xml);
 # show result
 print $doc-&gt;toString(1);
 # to create the type nicely
 use XML::Compile::Util qw/pack_type/;
 my $type   = pack_type 'myns', 'mytype';
 print $type;  # shows  {myns}mytype
 # using a compiled routines cache
 use XML::Compile::Cache;   # separate distribution
 my $schema = XML::Compile::Cache-&gt;new(...);
 # Show which data-structure is expected
 print $schema-&gt;template(PERL =&gt; $type);
 # Error handling tricks with Log::Report
 use Log::Report mode =&gt; 'DEBUG';  # enable debugging
 dispatcher SYSLOG =&gt; 'syslog';    # errors to syslog as well
 try { $reader-&gt;($data) };         # catch errors in $@</code></pre><h2>DESCRIPTION</h2>
<p>This module collects knowledge about one or more schemas. The most important method provided is <b>compile()</b>, which can create XML file readers and writers based on the schema information and some selected element or attribute type.</p>
<p>Various implementations use the translator, and more can be added later:</p>
<dl> 
<dt>&quot;$schema-&gt;compile('READER'...)&quot; translates XML to HASH</dt> 
<dd>The XML reader produces a HASH from a XML::LibXML::Node tree or an XML string. Those represent the input data. The values are checked. An error produced when a value or the data-structure is not according to the specs. <p>The CODE reference which is returned can be called with anything accepted by <b>dataToXML()</b>.</p> <p>Example: create an XML reader</p>  <pre> my $msgin  = $rules-&gt;compile(READER =&gt; '{myns}mytype');
 # or  ...  = $rules-&gt;compile(READER =&gt; pack_type('myns', 'mytype'));
 my $xml    = $parser-&gt;parse(&quot;some-xml.xml&quot;);
 my $hash   = $msgin-&gt;($xml);
    </pre> <p>or</p>  <pre> my $hash   = $msgin-&gt;('some-xml.xml');
 my $hash   = $msgin-&gt;($xml_string);
 my $hash   = $msgin-&gt;($xml_node);
    </pre> <p>with XML::Compile::Cache as schema object:</p>  <pre> $rules-&gt;addPrefix(m =&gt; 'myns');
 my $hash   = $rules-&gt;reader('m:mytype')-&gt;($xml);
    </pre> </dd> 
<dt>&quot;$schema-&gt;compile('WRITER', ...)&quot; translates HASH to XML</dt> 
<dd>The writer produces schema compliant XML, based on a Perl HASH. To get the data encoding correctly, you are required to pass a document object in which the XML nodes may get a place later. <p>Create an XML writer</p>  <pre> my $doc    = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
 my $write  = $schema-&gt;compile(WRITER =&gt; '{myns}mytype');
 my $xml    = $write-&gt;($doc, $hash);
 print $xml-&gt;toString;
    </pre> <p>alternative</p>  <pre> my $write  = $schema-&gt;compile(WRITER =&gt; 'myns#myid');
    </pre> <p>with XML::Compile::Cache as schema object:</p>  <pre> $rules-&gt;addPrefix(m =&gt; 'myns');
 my $xml    = $rules-&gt;writer('m:mytype')-&gt;($doc, $hash);
    </pre> </dd> 
<dt>&quot;$schema-&gt;template('XML', ...)&quot; creates an XML example</dt> 
<dd>Based on the schema, this produces an XML message as example. Schemas are usually so complex that people loose overview. This example may put you back on track, and used as starting point for many creating the XML version of the message.</dd> 
<dt>&quot;$schema-&gt;template('PERL', ...)&quot; creates an Perl example</dt> 
<dd>Based on the schema, this produces an Perl HASH structure (a bit like the output by Data::Dumper), which can be used as template for creating messages. The output contains documentation, and is usually much clearer than the schema itself.</dd> 
<dt>&quot;$schema-&gt;template('TREE', ...)&quot; creates a parse tree</dt> 
<dd>To be able to produce Perl-text and XML examples, the templater generates an abstract tree from the schema. That tree is returned here. Be warned that the structure is not fixed over releases: add regression tests for this to your project.</dd>
</dl>
<p>Be warned that the <b>schema is not validated</b>; you can develop schemas which do work well with this module, but are not valid according to W3C. In many cases, however, the translater will refuse to accept mistakes: mainly because it cannot produce valid code.</p>
<p>The values (both for reading as for writing) are strictly validated. However, the reader is sloppy with unexpected attributes, and many other things: that's too expensive to check.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile.</p>
<dl> 
<dt>XML::Compile::Schema-&gt;<b>new</b>( [$xmldata], %options )</dt> 
<dd>Details about many name-spaces can be organized with only a single schema object (actually, the data is administered in an internal XML::Compile::Schema::NameSpaces object) <p>The initial information is extracted from the $xmldata source. The $xmldata can be anything what is acceptable by <b>importDefinitions()</b>, which is everything accepted by <b>dataToXML()</b> or an ARRAY of those things. You may also add any OPTION accepted by <b>addSchemas()</b> to guide the understanding of the schema. When no $xmldata is provided, you can add it later with <b>importDefinitions()</b></p> <p>You can specify the hooks before you define the schemas the hooks work on: all schema information and all hooks are only used when the readers and writers get compiled.</p>  <pre> -Option            --Defined in     --Default
  block_namespace                      []
  hook                                 undef
  hooks                                []
  ignore_unused_tags                   &lt;false&gt;
  key_rewrite                          []
  parser_options      XML::Compile     &lt;many&gt;
  schema_dirs         XML::Compile     undef
  typemap                              {}
    </pre> </dd>
</dl> <dl> 
<dt>block_namespace =&gt; NAMESPACE|TYPE|HASH|CODE|ARRAY</dt> 
<dd>See <b>blockNamespace()</b></dd> 
<dt>hook =&gt; $hook|ARRAY</dt> 
<dd>See <b>addHook()</b>. Adds one $hook (HASH) or more at once.</dd> 
<dt>hooks =&gt; ARRAY</dt> 
<dd>Add one or more hooks. See <b>addHooks()</b>.</dd> 
<dt>ignore_unused_tags =&gt; BOOLEAN|REGEXP</dt> 
<dd>(WRITER) Usually, a &quot;mistake&quot; warning is produced when a user provides a data structure which contains more data than is needed for the XML message which is created; this will show structural problems. However, in some cases, you may want to play tricks with the data-structure and therefore disable this precausion. <p>With a REGEXP, you can have more control. Only keys which do match the expression will be ignored silently. Other keys (usually typos and other mistakes) will get reported. See &quot;Typemaps&quot;</p> </dd> 
<dt>key_rewrite =&gt; HASH|CODE|ARRAY</dt> 
<dd>Translate XML element local-names into different Perl keys. See &quot;Key rewrite&quot;.</dd> 
<dt>parser_options =&gt; HASH|ARRAY</dt> 
 
<dt>schema_dirs =&gt; $directory|ARRAY-OF-directories</dt> 
 
<dt>typemap =&gt; HASH</dt> 
<dd>HASH of Schema type to Perl object or Perl class. See &quot;Typemaps&quot;, the serialization of objects.</dd>
</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in XML::Compile.</p>
<dl> 
<dt>$obj-&gt;<b>addHook</b>($hook|LIST|undef)</dt> 
<dd>A $hook is specified as HASH or a LIST of PAIRS. When &quot;undef&quot;, this call is ignored. See <b>addHooks()</b> and &quot;Schema hooks&quot; below.</dd> 
<dt>$obj-&gt;<b>addHooks</b>( $hook, [$hook, ...] )</dt> 
<dd>Add multiple hooks at once. These must all be HASHes. See &quot;Schema hooks&quot; and <b>addHook()</b>. &quot;undef&quot; values are ignored.</dd> 
<dt>$obj-&gt;<b>addKeyRewrite</b>($predef|CODE|HASH, ...)</dt> 
<dd>Add new rewrite rules to the existing list (initially provided with new(key_rewrite)). The whole list of rewrite rules is returned. <p>&quot;PREFIXED&quot; rules will be applied first. Special care is taken that the prefix will not be called twice. The last added set of rewrite rules will be applied first. See &quot;Key rewrite&quot;.</p> </dd> 
<dt>$obj-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
 
<dt>XML::Compile::Schema-&gt;<b>addSchemaDirs</b>(@directories|$filename)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>addSchemas</b>($xml, %options)</dt> 
<dd>Collect all the schemas defined in the $xml data. The $xml parameter must be a XML::LibXML node, therefore it is advised to use <b>importDefinitions()</b>, which has a much more flexible way to specify the data. <p>When the object extends XML::Compile::Cache, the prefixes declared on the schema element will be taken as default prefixes.</p>  <pre> -Option                --Default
  attribute_form_default  &lt;undef&gt;
  element_form_default    &lt;undef&gt;
  filename                undef
  source                  undef
  target_namespace        &lt;undef&gt;
    </pre> </dd>
</dl> <dl> 
<dt>attribute_form_default =&gt; 'qualified'|'unqualified'</dt> 
 
<dt>element_form_default =&gt; 'qualified'|'unqualified'</dt> 
<dd>Overrule the default as found in the schema. Many old schemas (like WSDL11 and SOAP11) do not specify the correct default element form in the schema but only in the text.</dd> 
<dt>filename =&gt; FILENAME</dt> 
<dd>Explicitly state from which file the data is coming.</dd> 
<dt>source =&gt; STRING</dt> 
<dd>An indication where this schema data was found. If you use <b>dataToXML()</b> in LIST context, you get such an indication.</dd> 
<dt>target_namespace =&gt; NAMESPACE</dt> 
<dd>Overrule (or set) the target namespace in the schema.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>addTypemap</b>(PAIR)</dt> 
<dd>Synonym for <b>addTypemap()</b>.</dd> 
<dt>$obj-&gt;<b>addTypemaps</b>(PAIRS)</dt> 
<dd>Add new XML-Perl type relations. See &quot;Typemaps&quot;.</dd> 
<dt>$obj-&gt;<b>blockNamespace</b>($ns|$type|HASH|CODE|ARRAY)</dt> 
<dd>Block all references to a $ns or full $type, as if they do not appear in the schema. Specially useful if the schema includes references to old (deprecated) versions of itself which are not being used. It can also be used to block inclusion of huge structures which are not used, for increased compile performance, or to avoid buggy constructs. <p>These values can also be passed with new(block_namespace) and compile(block_namespace).</p> </dd> 
<dt>$obj-&gt;<b>hooks</b>( [&lt;'READER'|'WRITER'&gt;] )</dt> 
<dd>Returns the LIST of defined hooks (as HASHes). [1.36] When an action parameter is provided, it will only return a list with hooks added with that action value or no action at all.</dd> 
<dt>$obj-&gt;<b>useSchema</b>( $schema, [$schema, ...] )</dt> 
<dd>Pass a XML::Compile::Schema object, or extensions like XML::Compile::Cache, to be used as definitions as well. First, elements are looked-up in the current schema definition object. If not found the other provided $schema objects are checked in the order as they were added. <p>Searches for definitions do not recurse into schemas which are used by the used schema.</p> <p>example: use other Schema</p>  <pre>  my $wsdl = XML::Compile::WSDL-&gt;new($wsdl);
  my $geo  = Geo::GML-&gt;new(version =&gt; '3.2.1');
  # both $wsdl and $geo extend XML::Compile::Schema
  $wsdl-&gt;useSchema($geo);
    </pre> </dd>
</dl> <h3>Compilers</h3>
<p>Extends &quot;Compilers&quot; in XML::Compile.</p>
<dl> 
<dt>$obj-&gt;<b>compile</b>( &lt;'READER'|'WRITER'&gt;, $type, %options )</dt> 
<dd>Translate the specified ELEMENT (found in one of the read schemas) into a CODE reference which is able to translate between XML-text and a HASH. When the $type is &quot;undef&quot;, an empty LIST is returned. <p>The indicated $type is the starting-point for processing in the data-structure, a toplevel element or attribute name. The name must be specified in &quot;{url}name&quot; format, there the url is the name-space. An alternative is the &quot;url#id&quot; which refers to an element or type with the specific &quot;id&quot; attribute value.</p> <p>When a READER is created, a CODE reference is returned which needs to be called with XML, as accepted by <b>XML::Compile::dataToXML()</b>. Returned is a nested HASH structure which contains the data from contained in the XML. The transformation rules are explained below.</p> <p>When a WRITER is created, a CODE reference is returned which needs to be called with an XML::LibXML::Document object and a HASH, and returns a XML::LibXML::Node.</p> <p>Many %options below are <b>explained in more detailed</b> in the manual-page XML::Compile::Translate, which implements the compilation.</p>  <pre> -Option                        --Default
  abstract_types                  'ERROR'
  any_attribute                   undef
  any_element                     undef
  any_type                        &lt;returns string or node&gt;
  attributes_qualified            &lt;undef&gt;
  block_namespace                 []
  check_occurs                    &lt;true&gt;
  check_values                    &lt;true&gt;
  default_values                  &lt;depends on backend&gt;
  elements_qualified              &lt;undef&gt;
  hook                            undef
  hooks                           undef
  ignore_facets                   &lt;false&gt;
  ignore_unused_tags              &lt;false&gt;
  include_namespaces              &lt;true&gt;
  interpret_nillable_as_optional  &lt;false&gt;
  json_friendly                   &lt;false&gt;
  key_rewrite                     []
  mixed_elements                  'ATTRIBUTES'
  namespace_reset                 &lt;false&gt;
  output_namespaces               undef
  path                            &lt;expanded name of type&gt;
  permit_href                     &lt;false&gt;
  prefixes                        {}
  sloppy_floats                   &lt;false&gt;
  sloppy_integers                 &lt;false&gt;
  typemap                         {}
  use_default_namespace           &lt;false&gt;
  validation                      &lt;true&gt;
  xsi_type                        {}
  xsi_type_everywhere             &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>abstract_types =&gt; 'ERROR'|'ACCEPT'</dt> 
<dd>How to handle the use abstract types. Of course, they should not be used, but sometime they accidentally are. When set to &quot;ERROR&quot;, an error will be produced whenever an abstract type is encountered. &quot;ACCEPT&quot; will ignore the fact that the types are abstract, and treat them as non-abstract types.</dd> 
<dt>any_attribute =&gt; CODE|'TAKE_ALL'|'SKIP_ALL'</dt> 
<dd>[0.89, reader] In general, &quot;anyAttribute&quot; schema components cannot be handled automatically. If you need to create or process anyAttribute information, then read about wildcards in the DETAILS chapter of the manual-page for the specific back-end. [pre-0.89] this option was named &quot;anyElement&quot;, which will still work.</dd> 
<dt>any_element =&gt; CODE|'TAKE_ALL'|'SKIP_ALL'</dt> 
<dd>[0.89, reader] In general, &quot;any&quot; schema components cannot be handled automatically. If you need to create or process any information, then read about wildcards in the DETAILS chapter of the manual-page for the specific back-end. [pre-0.89] this option was named &quot;anyElement&quot;, which will still work.</dd> 
<dt>any_type =&gt; CODE</dt> 
<dd>[1.07] how to handle &quot;anyType&quot; type elements. Supported values depends on the backend, specializations of XML::Compile::Translate.</dd> 
<dt>attributes_qualified =&gt; &quot;ALL&quot;|&quot;NONE&quot;|BOOLEAN</dt> 
<dd>[1.44] Like option &quot;elements_qualified&quot;, but then for attributes.</dd> 
<dt>block_namespace =&gt; NAMESPACE|TYPE|HASH|CODE|ARRAY</dt> 
<dd>[reader] See <b>blockNamespace()</b>.</dd> 
<dt>check_occurs =&gt; BOOLEAN</dt> 
<dd>Whether code will be produced to do bounds checking on elements and blocks which may appear more than once. When the schema says that maxOccurs is 1, then that element becomes optional. When the schema says that maxOccurs is larger than 1, then the output is still always an ARRAY, but now of unrestricted length.</dd> 
<dt>check_values =&gt; BOOLEAN</dt> 
<dd>Whether code will be produce to check that the XML fields contain the expected data format. <p>Turning this off will improve the processing speed significantly, but is (of course) much less safe. Do not set it off when you expect data from external sources: validation is a crucial requirement for XML.</p> </dd> 
<dt>default_values =&gt; 'MINIMAL'|'IGNORE'|'EXTEND'</dt> 
<dd>[reader] How to treat default values as provided by the schema. With &quot;IGNORE&quot; (the writer default), you will see exactly what is specified in the XML or HASH. With &quot;EXTEND&quot; (the reader default) will show the default and fixed values in the result. &quot;MINIMAL&quot; does remove all fields which are the same as the default setting: simplifies. See &quot;Default Values&quot;.</dd> 
<dt>elements_qualified =&gt; &quot;TOP&quot;|&quot;ALL&quot;|&quot;NONE&quot;|BOOLEAN</dt> 
<dd>When defined, this will overrule the use of namespaces (as prefix) on elements in all schemas. When &quot;ALL&quot; or a true value is given, then all elements will be used qualified. When &quot;NONE&quot; or a false value is given, the XML will not produce or process prefixes on any element. <p>All top-level elements (and attributes) will be used in a name-space qualified way, if they have a targetNamespace. Some applications require some global element with qualification, so refuse global elements which have no qualification. Using the &quot;TOP&quot; setting, the compiler checks that the targetNamespace exists.</p> <p>The &quot;form&quot; attributes in the schema will be respected; overrule the effects of this option. Use hooks when you need to fix name-space use in more subtile ways.</p> <p>With &quot;element_form_default&quot;, you can correct whole schema's about their name-space behavior.</p> <p>Change in [1.44]: &quot;TOP&quot; before enforced a name-space on the top-level. There should always be a name-space on the top element. It got changed into that &quot;TOP&quot; checks that the globals have a targetNamespace.</p> </dd> 
<dt>hook =&gt; $hook|ARRAY-OF-hooks</dt> 
<dd>Define one or more processing $hooks. See &quot;Schema hooks&quot; below. These hooks are only active for this compiled entity, where <b>addHook()</b> and <b>addHooks()</b> can be used to define hooks which are used for all results of <b>compile()</b>. The hooks specified with the &quot;hook&quot; or &quot;hooks&quot; option are run before the global definitions.</dd> 
<dt>hooks =&gt; $hook|ARRAY-OF-hooks</dt> 
<dd>Alternative for option &quot;hook&quot;.</dd> 
<dt>ignore_facets =&gt; BOOLEAN</dt> 
<dd>Facets influence the formatting and range of values. This does not come cheap, so can be turned off. It affects the restrictions set for a simpleType. The processing speed will improve, but validation is a crucial requirement for XML: please do not turn this off when the data comes from external sources.</dd> 
<dt>ignore_unused_tags =&gt; BOOLEAN|REGEXP</dt> 
<dd>[writer] Overrules what is set with new(ignore_unused_tags).</dd> 
<dt>include_namespaces =&gt; BOOLEAN|CODE</dt> 
<dd>[writer] Indicates whether the namespace declaration should be included on the top-level element. If not, you may continue with the same name-space table to combine various XML components into one, and add the namespaces later. No namespace definition can be added the production rule produces an attribute. <p>When a CODE reference is passed, it will be called for each namespace to decide whether it should be included or not. When true, it will we added. The CODE is called with a namespace, its prefix, and the number of times it was used for that schema element translator.</p> </dd> 
<dt>interpret_nillable_as_optional =&gt; BOOLEAN</dt> 
<dd>Found in the schema wild-life: people who think that nillable means optional. Not too hard to fix. For the WRITER, you still have to state NIL explicitly, but the elements are not constructed. The READER will output NIL when the nillable elements are missing.</dd> 
<dt>json_friendly =&gt; BOOLEAN</dt> 
<dd>[1.55] When enabled, booleans will be blessed in Types::Serialiser booleans. Floats get nummified. Together, this will make the output of the reader usable as JSON without any further conversion.</dd> 
<dt>key_rewrite =&gt; HASH|CODE|ARRAY</dt> 
<dd>Add key rewrite rules to the front of the list of rules, as set by new(key_rewrite) and <b>addKeyRewrite()</b>. See &quot;Key rewrite&quot;</dd> 
<dt>mixed_elements =&gt; CODE|PREDEFINED</dt> 
<dd>[reader] What to do when mixed schema elements are to be processed. Read more in the &quot;DETAILS&quot; section below.</dd> 
<dt>namespace_reset =&gt; BOOLEAN</dt> 
<dd>[writer] Use the same prefixes in &quot;prefixes&quot; as with some other compiled piece, but reset the counts to zero first.</dd> 
<dt>output_namespaces =&gt; HASH|ARRAY-of-PAIRS</dt> 
<dd>[Pre-0.87] name for the &quot;prefixes&quot; option. Deprecated.</dd> 
<dt>path =&gt; STRING</dt> 
<dd>Prepended to each error report, to indicate the location of the error in the XML-Scheme tree.</dd> 
<dt>permit_href =&gt; BOOLEAN</dt> 
<dd>[reader] When parsing SOAP-RPC encoded messages, the elements may have a &quot;href&quot; attribute pointing to an object with &quot;id&quot;. The READER will return the unparsed, unresolved node when the attribute is detected, and the SOAP-RPC decoder will have to discover and resolve it.</dd> 
<dt>prefixes =&gt; HASH|ARRAY-of-PAIRS</dt> 
<dd>Can be used to pre-define prefixes for namespaces (for 'WRITER' or key rewrite) for instance to reserve common abbreviations like &quot;soap&quot; for external use. Each entry in the hash has as key the namespace uri. The value is a hash which contains &quot;uri&quot;, &quot;prefix&quot;, and &quot;used&quot; fields. Pass a reference to a private hash to catch this index. An ARRAY with prefix, uri PAIRS is simpler.  <pre> prefixes =&gt; [ mine =&gt; $myns, two =&gt; $twons ]
 prefixes =&gt; { $myns =&gt; 'mine', $twons =&gt; 'two' }
 # the previous is short for:
 prefixes =&gt; { $myns  =&gt; [ uri =&gt; $myns, prefix =&gt; 'mine', used =&gt; 0 ]
             , $twons =&gt; [ uri =&gt; $twons, prefix =&gt; 'two', ...] };
    </pre> </dd> 
<dt>sloppy_floats =&gt; BOOLEAN</dt> 
<dd>[reader] The float types of XML are all quite big, and support NaN, INF, and -INF. Perl's normal floats do not, and therefore Math::BigFloat is used. This, however, is slow. When true, you will crash on any value which is not understood by Perl's default float... but run much faster. See also &quot;sloppy_integers&quot;.</dd> 
<dt>sloppy_integers =&gt; BOOLEAN</dt> 
<dd>[reader] The XML &quot;integer&quot; data-types must support at least 18 digits, which is larger than Perl's 32 bit internal integers. Therefore, the implementation will use Math::BigInt objects to handle them. However, often an simple &quot;int&quot; type whould have sufficed, but the XML designer was lazy. A long is much faster to handle. Set this flag to use &quot;int&quot; as fast (but inprecise) replacements. <p>Be aware that &quot;Math::BigInt&quot; and &quot;Math::BigFloat&quot; objects are nearly but not fully transparently mimicking the behavior of Perl's ints and floats. See their respective manual-pages. Especially when you wish for some performance, you should optimize access to these objects to avoid expensive copying which is exactly the spot where the differences are.</p> <p>You can also improve the speed of Math::BigInt by installing Math::BigInt::GMP. Add &quot;use Math::BigInt try =&gt; 'GMP';&quot; to the top of your main script to get more performance.</p> </dd> 
<dt>typemap =&gt; HASH</dt> 
<dd>Add this typemap to the relations defined by new(typemap) or <b>addTypemaps()</b></dd> 
<dt>use_default_namespace =&gt; BOOLEAN</dt> 
<dd>[0.91, writer] When mixing qualified and unqualified namespaces, then the use of a default namespace can be quite confusing: a name-space without prefix. Therefore, by default, all qualified elements will have an explicit prefix.</dd> 
<dt>validation =&gt; BOOLEAN</dt> 
<dd>XML message must be validated, to lower the chance on abuse. However, of course, it costs performance which is only partially compensated by fewer checks in your code. This flag overrules the &quot;check_values&quot;, &quot;check_occurs&quot;, and &quot;ignore_facets&quot;.</dd> 
<dt>xsi_type =&gt; HASH</dt> 
<dd>See &quot;Handling xsi:type&quot;. The HASH maps types as mentioned in the schema, to extensions of those types which are addressed via the horrible &quot;xsi:type&quot; construct. When you specify &quot;AUTO&quot; as value for some type, the translator tries collect possible xsi:type values from the loaded schemas. This may be slow and may produce imperfect results.</dd> 
<dt>xsi_type_everywhere =&gt; BOOLEAN</dt> 
<dd>[1.48, writer] Add an &quot;xsi:type&quot; attribute to all elements, for instance as used in SOAP RPC/encoded. The type added is the type according to the schema, unless the &quot;xsi:type&quot; is already present on an element for some other reason. <p>Be aware that this option has a different purpose from &quot;xsi_type&quot;. In this case, we do add exactly the type specified in the xsd to each element which does not have an &quot;xsi:type&quot; attribute yet. The &quot;xsi_type&quot; on the other hand, implements the (mis-)feature that the element's content may get replaced by any extended type with this dynamic flag.</p> </dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>compileType</b>( &lt;'READER'|'WRITER'&gt;, $type, %options )</dt> 
<dd>This is a hack to be able to process components of SOAP messages, which are only specified by type. Probably (hopefully) you do no need it. All %options are the same as for <b>compile()</b>.</dd> 
<dt>$obj-&gt;<b>dataToXML</b>($node|REF-XML|XML-STRING|$filename|$fh|$known)</dt> 
 
<dt>XML::Compile::Schema-&gt;<b>dataToXML</b>( $node|REF-XML|XML-STRING|$filename|$fh|$known )</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>initParser</b>(%options)</dt> 
 
<dt>XML::Compile::Schema-&gt;<b>initParser</b>(%options)</dt> 
<dd>Inherited, see &quot;Compilers&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>template</b>( &lt;'XML'|'PERL'|'TREE'&gt;, $element, %options )</dt> 
<dd>Schema's can be horribly complex and unreadible. Therefore, this template method can be called to create an example which demonstrates how data of the specified $element shown as XML or Perl is organized in practice. <p>The 'TREE' template returns the intermediate parse tree, which gets formatted into the XML or Perl example. This is not a stable interface: it may change without much notice.</p> <p>Some %options are explained in XML::Compile::Translate. There are some extra %options defined for the final output process.</p> <p>The templates produced are <b>not always correct</b>. Please contribute improvements: read and understand the comments in the text.</p>  <pre> -Option              --Default
  abstract_types        'ERROR'
  attributes_qualified  &lt;undef&gt;
  elements_qualified    &lt;undef&gt;
  include_namespaces    &lt;true&gt;
  indent                &quot; &quot;
  key_rewrite           []
  output_style          1
  show_comments         ALL
  skip_header           &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>abstract_types =&gt; 'ERROR'|'ACCEPT'</dt> 
<dd>By default, do not show abstract types in the output.</dd> 
<dt>attributes_qualified =&gt; BOOLEAN</dt> 
 
<dt>elements_qualified =&gt; 'ALL'|'TOP'|'NONE'|BOOLEAN</dt> 
 
<dt>include_namespaces =&gt; BOOLEAN|CODE</dt> 
 
<dt>indent =&gt; STRING</dt> 
<dd>The leading indentation string per nesting. Must start with at least one blank.</dd> 
<dt>key_rewrite =&gt; HASH|CODE|ARRAY</dt> 
 
<dt>output_style =&gt; 1|2</dt> 
<dd>[1.61] Style 2 is a little different.</dd> 
<dt>show_comments =&gt; STRING|'ALL'|'NONE'</dt> 
<dd>A comma separated list of tokens, which explain what kind of comments need to be included in the output. The available tokens are: &quot;struct&quot;, &quot;type&quot;, &quot;occur&quot;, &quot;facets&quot;. A value of &quot;ALL&quot; will select all available comments. The &quot;NONE&quot; or empty string will exclude all comments.</dd> 
<dt>skip_header =&gt; BOOLEAN</dt> 
<dd>Skip the comment header from the output.</dd>
</dl>  <h3>Administration</h3>
<p>Extends &quot;Administration&quot; in XML::Compile.</p>
<dl> 
<dt>$obj-&gt;<b>doesExtend</b>($exttype, $basetype)</dt> 
<dd>Returns true when the $exttype extends the $basetype. See <b>XML::Compile::Schema::NameSpaces::doesExtend()</b></dd> 
<dt>$obj-&gt;<b>elements</b>()</dt> 
<dd>List all elements, defined by all schemas sorted alphabetically.</dd> 
<dt>$obj-&gt;<b>findSchemaFile</b>($filename)</dt> 
 
<dt>XML::Compile::Schema-&gt;<b>findSchemaFile</b>($filename)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>importDefinitions</b>($xmldata, %options)</dt> 
<dd>Import (include) the schema information included in the $xmldata. The $xmldata must be acceptable for <b>dataToXML()</b>. The resulting node and all the %options are passed to <b>addSchemas()</b>. The schema node does not need to be the top element: any schema node found in the data will be decoded. <p>Returned is a list of XML::Compile::Schema::Instance objects, for each processed schema component.</p> <p>If your program imports the same string or file definitions multiple times, it will re-use the schema information from the first import. This removal of duplications will not work for open files or pre-parsed XML structures.</p> <p>As an extension to the handling <b>dataToXML()</b> provides, you can specify an ARRAY of things which are acceptable to &quot;dataToXML&quot;. This way, you can specify multiple resources at once, each of which will be processed with the same %options.</p>  <pre> -Option --Default
  details  &lt;from XMLDATA&gt;
    </pre> </dd>
</dl> <dl> 
<dt>details =&gt; HASH</dt> 
<dd>Overrule the details information about the source of the data.</dd>
</dl> <p>example: of use of importDefinitions</p>

<pre>  my $schema = XML::Compile::Schema-&gt;new;
  $schema-&gt;importDefinitions('my-spec.xsd');
  my $other = &quot;&lt;schema&gt;...&lt;/schema&gt;&quot;;  # use 'HERE' documents!
  my @specs = ('my-spec.xsd', 'types.xsd', $other);
  $schema-&gt;importDefinitions(\@specs, @options);
</pre> <dl> 
<dt>$obj-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
 
<dt>XML::Compile::Schema-&gt;<b>knownNamespace</b>($ns|PAIRS)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd> 
<dt>$obj-&gt;<b>namespaces</b>()</dt> 
<dd>Returns the XML::Compile::Schema::NameSpaces object which is used to collect schemas.</dd> 
<dt>$obj-&gt;<b>printIndex</b>( [$fh], %options )</dt> 
<dd>Print all the elements which are defined in the schemas to the $fh (by default the selected handle). %options are passed to <b>XML::Compile::Schema::NameSpaces::printIndex()</b> and <b>XML::Compile::Schema::Instance::printIndex()</b>.</dd> 
<dt>$obj-&gt;<b>types</b>()</dt> 
<dd>List all types, defined by all schemas sorted alphabetically.</dd> 
<dt>$obj-&gt;<b>walkTree</b>($node, CODE)</dt> 
<dd>Inherited, see &quot;Administration&quot; in XML::Compile</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile.</p> <h3>Distribution collection overview</h3>
<p>Extends &quot;Distribution collection overview&quot; in XML::Compile.</p> <h3>Comparison</h3>
<p>Extends &quot;Comparison&quot; in XML::Compile.</p> <h3>Collecting definitions</h3>
<p>When starting an application, you will need to read the schema definitions. This is done by instantiating an object via <b>XML::Compile::Schema::new()</b> or <b>XML::Compile::WSDL11::new()</b>. The WSDL11 object has a schema object internally.</p>
<p>Schemas may contains &quot;import&quot; and &quot;include&quot; statements, which specify other resources for definitions. In the idea of the XML design team, those files should be retrieved automatically via an internet connection from the &quot;schemaLocation&quot;. However, this is a bad concept; in XML::Compile modules you will have to explicitly provide filenames on local disk using <b>importDefinitions()</b> or <b>XML::Compile::WSDL11::addWSDL()</b>.</p>
<p>There are various reasons why I, the author of this module, think the dynamic automatic internet imports are a bad idea. First: you do not always have a working internet connection (travelling with a laptop in a train). Your implementation should work the same way under all environmental circumstances! Besides, I do not trust remote files on my system, without inspecting them. Most important: I want to run my regression tests before using a new version of the definitions, so I do not want to have a remote server change the agreements without my knowledge.</p>
<p>So: before you start, you will need to scan (recursively) the initial schema or wsdl file for &quot;import&quot; and &quot;include&quot; statements, and collect all these files from their &quot;schemaLocation&quot; into files on local disk. In your program, call <b>importDefinitions()</b> on all of them -in any order- before you call <b>compile()</b>.</p>
<p><i>Organizing your definitions</i></p>
<p>One nice feature to help you organize (especially useful when you package your code in a distribution), is to add these lines to the beginning of your code:</p>

<pre>  package My::Package;
  XML::Compile-&gt;addSchemaDirs(__FILE__);
  XML::Compile-&gt;knownNamespace('http://myns' =&gt; 'myns.xsd', ...);
</pre>
<p>Now, if the package file is located at &quot;SomeThing/My/Package.pm&quot;, the definion of the namespace should be kept in &quot;SomeThing/My/Package/xsd/myns.xsd&quot;.</p>
<p>Somewhere in your program, you have to load these definitions:</p>

<pre>  # absolute or relative path is always possible
  $schema-&gt;importDefinitions('SomeThing/My/Package/xsd/myns.xsd');
  # relative search path extended by addSchemaDirs
  $schema-&gt;importDefinitions('myns.xsd');
  # knownNamespace improves abstraction
  $schema-&gt;importDefinitions('http://myns');
</pre>
<p>Very probably, the namespace is already in some variable:</p>

<pre>  use XML::Compile::Schema;
  use XML::Compile::Util  'pack_type';
  my $myns   = 'http://some-very-long-uri';
  my $schema = XML::Compile::Schema-&gt;new($myns);
  my $mytype = pack_type $myns, $myelement;
  my $reader = $schema-&gt;compileClient(READER =&gt; $mytype);
</pre> <h3>Addressing components</h3>
<p>Normally, external users can only address elements within a schema, and types are hidden to be used by other schemas only. For this reason, it is permitted to create an element and a type with the same name.</p>
<p>The compiler requires a starting-point. This can either be an element name or an element's id. The format of the element name is &quot;{namespace-uri}localname&quot;, for instance</p>

<pre> {http://library}book
</pre>
<p>You may also start with</p>

<pre> http://www.w3.org/2001/XMLSchema#float
</pre>
<p>as long as this ID refers to a top-level element, not a type.</p>
<p>When you use a schema without &quot;targetNamespace&quot; (which is bad practice, but sometimes people really do not understand the beneficial aspects of the use of namespaces) then the elements can be addressed as &quot;{}name&quot; or simple &quot;name&quot;.</p> <h3>Representing data-structures</h3>
<p>The code will do its best to produce a correct translation. For instance, an accidental 1.9999 will be converted into 2 when the schema says that the field is an &quot;int&quot;. It will also strip superfluous blanks when the data-type permits. Especially watch-out for the &quot;Integer&quot; types, which produce Math::BigInt objects unless compile(sloppy_integers) is used.</p>
<p>Elements can be complex, and themselve contain elements which are complex. In the Perl representation of the data, this will be shown as nested hashes with the same structure as the XML.</p>
<p>You should not take tare of character encodings, whereas XML::LibXML is doing that for us: you shall not escape characters like &quot;&lt;&quot; yourself.</p>
<p>The schemas define kinds of data types. There are various ways to define them (with restrictions and extensions), but for the resulting data structure is that knowledge not important.</p>
<p><i>simpleType</i></p>
<p>A single value. A lot of single value data-types are built-in (see XML::Compile::Schema::BuiltInTypes).</p>
<p>Simple types may have range limiting restrictions (facets), which will be checked by default. Types may also have some white-space behavior, for instance blanks are stripped from integers: before, after, but also inside the number representing string.</p>
<p>Note that some of the reader hooks will alter the single value of these elements into a HASH like used for the complexType/simpleContent (next paragraph), to be able to return some extra collected information.</p>
<p><b>. Example: typical simpleType</b></p>
<p>In XML, it looks like this:</p>

<pre> &lt;test1&gt;42&lt;/test1&gt;
</pre>
<p>In the HASH structure, the data will be represented as</p>

<pre> test1 =&gt; 42
</pre>
<p>With reader hook &quot;after =&gt; 'XML_NODE'&quot; hook applied, it will become</p>

<pre> test1 =&gt; { _ =&gt; 42
          , _XML_NODE =&gt; $obj
          }
</pre>
<p><i>complexType/simpleContent</i></p>
<p>In this case, the single value container may have attributes. The number of attributes can be endless, and the value is only one. This value has no name, and therefore gets a predefined name &quot;_&quot;.</p>
<p>When passed to the writer, you may specify a single value (not the whole HASH) when no attributes are used.</p>
<p><b>. typical simpleContent example</b></p>
<p>In XML, this looks like this:</p>

<pre> &lt;test2 question=&quot;everything&quot;&gt;42&lt;/test2&gt;
</pre>
<p>As a HASH, this shows as</p>

<pre> test2 =&gt; { _ =&gt; 42
          , question =&gt; 'everything'
          }
</pre>
<p>When specified in the writer, when no attributes are need, you can use either form:</p>

<pre>  test3 =&gt; { _ =&gt; 7 }
  test3 =&gt; 7
</pre>
<p><i>complexType and complexType/complexContent</i></p>
<p>These containers not only have attributes, but also multiple values as content. The &quot;complexContent&quot; is used to create inheritance structures in the data-type definition. This does not affect the XML data package itself.</p>
<p><b>. Example: typical complexType element</b></p>
<p>The XML could look like:</p>

<pre> &lt;test3 question=&quot;everything&quot; by=&quot;mouse&quot;&gt;
   &lt;answer&gt;42&lt;/answer&gt;
   &lt;when&gt;5 billion BC&lt;/when&gt;
 &lt;/test3&gt;
</pre>
<p>Represented as HASH, this looks like</p>

<pre> test3 =&gt; { question =&gt; 'everything'
          , by       =&gt; 'mouse'
          , answer   =&gt; 42
          , when     =&gt; '5 billion BC'
          }
</pre>
<p><i>Manually produced XML NODE</i></p>
<p>For a WRITER, you may also specify a XML::LibXML::Node anywhere.</p>

<pre> test1 =&gt; $doc-&gt;createTextNode('42');
 test3 =&gt; $doc-&gt;createElement('ariba');
</pre>
<p>This data-structure is used without validation, so you are fully on your own with this one. Typically, nodes are produced by hooks to implement work-arounds.</p>
<p><i>Occurence</i></p>
<p>A second factor which determines the data-structure is the element occurrence. Usually, elements have to appear once and exactly once on a certain location in the XML data structure. This order is automatically produced by this module. But elements may appear multiple times.</p>
<dl> 
<dt>usual case</dt> 
<dd>The default behavior for an element (in a sequence container) is to appear exactly once. When missing, this is an error.</dd> 
<dt>maxOccurs larger than 1</dt> 
<dd>In this case, the element or particle block can appear multiple times. Multiple values are kept in an ARRAY within the HASH. Non-schema based XML modules do not return a single value as an ARRAY, which makes that code more complicated. But in our case, we know the expected amount beforehand. <p>When the maxOccurs larger than 1 is specified for an element, an ARRAY of those elements is produced. When it is specified for a block (sequence, choice, all, group), then an ARRAY of HASHes is returned. See the special section about this subject.</p> <p>An error is produced when the number of elements found is less than &quot;minOccurs&quot; (defaults to 1) or more than &quot;maxOccurs&quot; (defaults to 1), unless compile(check_occurs) is &quot;false&quot;.</p> <p>Example elements with maxOccurs larger than 1. In the schema:</p>  <pre> &lt;element name=&quot;a&quot; type=&quot;int&quot; maxOccurs=&quot;unbounded&quot; /&gt;
 &lt;element name=&quot;b&quot; type=&quot;int&quot; /&gt;
    </pre> <p>In the XML message:</p>  <pre> &lt;a&gt;12&lt;/a&gt;&lt;a&gt;13&lt;/a&gt;&lt;b&gt;14&lt;/b&gt;
    </pre> <p>In the Perl representation:</p>  <pre> a =&gt; [12, 13], b =&gt; 14
    </pre> </dd> 
<dt>value is &quot;NIL&quot;</dt> 
<dd>When an element is nillable, that is explicitly represented as a &quot;NIL&quot; constant string.</dd> 
<dt>use=&quot;optional&quot; or minOccurs=&quot;0&quot;</dt> 
<dd>The element may be skipped. When found it is a single value.</dd> 
<dt>use=&quot;forbidden&quot;</dt> 
<dd>When the element is found, an error is produced.</dd> 
<dt>default=&quot;value&quot;</dt> 
<dd>When the XML does not contain the element, the default value is used... but only if this element's container exists. This has no effect on the writer.</dd> 
<dt>fixed=&quot;value&quot;</dt> 
<dd>Produce an error when the value is not present or different (after the white-space rules where applied).</dd>
</dl>
<p><i>Default Values</i></p>
<p>[added in v0.91] With compile(default_values) you can control how much information about default values defined by the schema will be passed into your program.</p>
<p>The choices, available for both READER and WRITER, are:</p>
<dl> 
<dt>&quot;IGNORE&quot; (the WRITER's standard behavior)</dt> 
<dd>Only include element and attribute values in the result if they are in the XML message. Behaviorally, this treats elements with default values as if they are just optional. The WRITER does not try to be smarter than you.</dd> 
<dt>&quot;EXTEND&quot; (the READER's standard behavior)</dt> 
<dd>If some element or attribute is not in the source but has a default in the schema, that value will be produced. This is very convenient for the READER, because your application does not have to hard-code the same constant values as defaults as well.</dd> 
<dt>&quot;MINIMAL&quot;</dt> 
<dd>Only produce the values which differ from the defaults. This choice is useful when producing XML, to reduce the size of the output.</dd>
</dl>
<p><b>. Example: use of default_values EXTEND</b></p>
<p>Let us process a schema using the schema schema. A schema file can contain lines like this:</p>

<pre> &lt;element minOccurs=&quot;0&quot; ref=&quot;myelem&quot;/&gt;
</pre>
<p>In mode &quot;EXTEND&quot; (the READER default), this gets translated into:</p>

<pre> element =&gt; { ref =&gt; 'myelem', maxOccurs =&gt; 1
            , minOccurs =&gt; 0, nillable =&gt; 0 };
</pre>
<p>With &quot;EXTEND&quot; in the READER, all schema information is used to provide a complete overview of available information. Your code does not need to check whether the attributes were available or not: attributes with defaults or fixed values are automatically added.</p>
<p>Again mode &quot;EXTEND&quot;, now for the writer:</p>

<pre> element =&gt; { ref =&gt; 'myelem', minOccurs =&gt; 0 };
 &lt;element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; ref=&quot;myelem&quot; nillable=&quot;0&quot;/&gt;
</pre>
<p><b>. Example: use of default_values IGNORE</b></p>
<p>With option &quot;default_values&quot; set to &quot;IGNORE&quot; (the WRITER default), you would get</p>

<pre> element =&gt; { ref =&gt; 'myelem', maxOccurs =&gt; 1, minOccurs =&gt; 0 }
 &lt;element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; ref=&quot;myelem&quot;/&gt;
</pre>
<p>The same in both translation directions. The nillable attribute is not used, so will not be shown by the READER. The writer does not try to be smart, so does not add the nillable default.</p>
<p><b>. Example: use of default_values MINIMAL</b></p>
<p>With option &quot;default_values&quot; set to &quot;MINIMAL&quot;, the READER would do this:</p>

<pre> &lt;element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; ref=&quot;myelem&quot;/&gt;
 element =&gt; { ref =&gt; 'myelem', minOccurs =&gt; 0 }
</pre>
<p>The maxOccurs default is &quot;1&quot;, so will not be included, minimalizing the size of the HASH.</p>
<p>For the WRITER:</p>

<pre> element =&gt; { ref =&gt; 'myelem', minOccurs =&gt; 0, nillable =&gt; 0 }
 &lt;element minOccurs=&quot;0&quot; ref=&quot;myelem&quot;/&gt;
</pre>
<p>because the default value for nillable is '0', it will not show as attribute value.</p>
<p><i>Repetative blocks</i></p>
<p>Particle blocks come in four shapes: &quot;sequence&quot;, &quot;choice&quot;, &quot;all&quot;, and &quot;group&quot; (an indirect block). This also affects &quot;substitutionGroups&quot;.</p>
<p>repetative sequence, choice, all</p>
<p>In situations like this:</p>

<pre>  &lt;element name=&quot;example&quot;&gt;
    &lt;complexType&gt;
      &lt;sequence&gt;
        &lt;element name=&quot;a&quot; type=&quot;int&quot; /&gt;
        &lt;sequence&gt;
          &lt;element name=&quot;b&quot; type=&quot;int&quot; /&gt;
        &lt;/sequence&gt;
        &lt;element name=&quot;c&quot; type=&quot;int&quot; /&gt;
      &lt;/sequence&gt;
    &lt;/complexType&gt;
  &lt;/element&gt;
</pre>
<p>(yes, schemas are verbose) the data structure is</p>

<pre>  &lt;example&gt; &lt;a&gt;1&lt;/a&gt; &lt;b&gt;2&lt;/b&gt; &lt;c&gt;3&lt;/c&gt; &lt;/example&gt;
</pre>
<p>the Perl representation is <i>flattened</i>, into</p>

<pre>  example =&gt; { a =&gt; 1, b =&gt; 2, c =&gt; 3 }
</pre>
<p>Ok, this is very simple. However, schemas can use repetition:</p>

<pre>  &lt;element name=&quot;example&quot;&gt;
    &lt;complexType&gt;
      &lt;sequence&gt;
        &lt;element name=&quot;a&quot; type=&quot;int&quot; /&gt;
        &lt;sequence minOccurs=&quot;0&quot; maxOccurs=&quot;unbounded&quot;&gt;
          &lt;element name=&quot;b&quot; type=&quot;int&quot; /&gt;
        &lt;/sequence&gt;
        &lt;element name=&quot;c&quot; type=&quot;int&quot; /&gt;
      &lt;/sequence&gt;
    &lt;/complexType&gt;
  &lt;/element&gt;
</pre>
<p>The XML message may be:</p>

<pre>  &lt;example&gt; &lt;a&gt;1&lt;/a&gt; &lt;b&gt;2&lt;/b&gt; &lt;b&gt;3&lt;/b&gt; &lt;b&gt;4&lt;/b&gt; &lt;c&gt;5&lt;/c&gt; &lt;/example&gt;
</pre>
<p>Now, the perl representation needs to produce an array of the data in the repeated block. This array needs to have a name, because more of these blocks may appear together in a construct. The <b>name of the</b> <b>block</b> is derived from the <i>type of block</i> and the name of the <i>first</i> <i>element</i> in the block, regardless whether that element is present in the data or not.</p>
<p>So, our example data is translated into (and vice versa)</p>

<pre>  example =&gt;
    { a     =&gt; 1
    , seq_b =&gt; [ {b =&gt; 2}, {b =&gt; 3}, {b =&gt; 4} ]
    , c     =&gt; 5
    }
</pre>
<p>The following label is used, based on the name of the first element (say &quot;xyz&quot;) as defined in the schema (not in the actual message): <br/> seq_xyz sequence with maxOccurs &gt; 1 <br/> cho_xyz choice with maxOccurs &gt; 1 <br/> all_xyz all with maxOccurs &gt; 1</p>
<p>When you have compile(key_rewrite) option PREFIXED, and you have explicitly assigned the prefix &quot;xs&quot; to the schema namespace (See compile(prefixes)), then those names will respectively be &quot;seq_xs_xyz&quot;, &quot;cho_xs_xyz&quot;, &quot;all_xs_xyz&quot;.</p>
<p><b>. Example: always an array with maxOccurs larger than 1</b></p>
<p>Even when there is only one element found, it will be returned as ARRAY (of one element). Therefore, you can write</p>

<pre> my $data = $reader-&gt;($xml);
 foreach my $a ( @{$data-&gt;{a}} ) {...}
</pre>
<p><b>. Example: blocks with maxOccurs larger than 1</b></p>
<p>In the schema: <br/> &lt;sequence maxOccurs=&quot;5&quot;&gt; <br/> &lt;element name=&quot;a&quot; type=&quot;int&quot; /&gt; <br/> &lt;element name=&quot;b&quot; type=&quot;int&quot; /&gt; <br/> &lt;/sequence&gt;</p>
<p>In the XML message: <br/> &lt;a&gt;15&lt;/a&gt;&lt;b&gt;16&lt;/b&gt;&lt;a&gt;17&lt;/a&gt;&lt;b&gt;18&lt;/b&gt;</p>
<p>In Perl representation: <br/> seq_a =&gt; [ {a =&gt; 15, b =&gt; 16}, {a =&gt; 17, b =&gt; 18} ]</p>
<p>repetative groups</p>
<p>[behavioral change in 0.93] In contrast to the normal particle blocks, as described above, do the groups have names. In this case, we do not need to take the name of the first element, but can use the group name. It will still have &quot;gr_&quot; appended, because groups can have the same name as an element or a type(!)</p>
<p>Blocks within the group definition cannot be repeated.</p>
<p><b>. Example: groups with maxOccurs larger than 1</b></p>

<pre> &lt;element name=&quot;top&quot;&gt;
   &lt;complexType&gt;
     &lt;sequence&gt;
       &lt;group ref=&quot;ns:xyz&quot; maxOccurs=&quot;unbounded&quot;&gt;
     &lt;/sequence&gt;
   &lt;/complexType&gt;
 &lt;/element&gt;
 &lt;group name=&quot;xyz&quot;&gt;
   &lt;sequence&gt;
     &lt;element name=&quot;a&quot; type=&quot;int&quot; /&gt;
     &lt;element name=&quot;b&quot; type=&quot;int&quot; /&gt;
   &lt;/sequence&gt;
 &lt;/group&gt;
</pre>
<p>translates into</p>

<pre>  gr_xyz =&gt; [ {a =&gt; 42, b =&gt; 43}, {a =&gt; 44, b =&gt; 45} ]
</pre>
<p>repetative substitutionGroups</p>
<p>For <b>substitutionGroup</b>s which are repeating, the <i>name of the base</i> <i>element</i> is used (the element which has attribute &quot;&lt;abstract=&quot;true&quot;&quot;&gt;. We do need this array, because the order of the elements within the group may be important; we cannot group the elements based to the extended element's name.</p>
<p>In an example substitutionGroup, the Perl representation will be something like this:</p>

<pre>  base-element-name =&gt;
    [ { extension-name  =&gt; $data1 }
    , { other-extension =&gt; $data2 }
    ]
</pre>
<p>Each HASH has only one key.</p>
<p><i>List type</i></p>
<p>List simpleType objects are also represented as ARRAY, like elements with a minOccurs or maxOccurs unequal 1.</p>
<p><b>. Example: with a list of ints</b></p>

<pre>  &lt;test5&gt;3 8 12&lt;/test5&gt;
</pre>
<p>as Perl structure:</p>

<pre>  test5 =&gt; [3, 8, 12]
</pre>
<p><i>Using substitutionGroup constructs</i></p>
<p>A substitution group is kind-of choice between alternative (complex) types. However, in this case roles have reversed: instead a &quot;choice&quot; which lists the alternatives, here the alternative elements register themselves as valid for an abstract (<i>head</i>) element. All alternatives should be extensions of the head element's type, but there is no way to check that.</p>
<p><b>. Example: substitutionGroup</b></p>

<pre> &lt;xs:element name=&quot;price&quot;  type=&quot;xs:int&quot; abstract=&quot;true&quot; /&gt;
 &lt;xs:element name=&quot;euro&quot;   type=&quot;xs:int&quot; substitutionGroup=&quot;price&quot; /&gt;
 &lt;xs:element name=&quot;dollar&quot; type=&quot;xs:int&quot; substitutionGroup=&quot;price&quot; /&gt;
 &lt;xs:element name=&quot;product&quot;&gt;
   &lt;xs:complexType&gt;
      &lt;xs:element name=&quot;name&quot; type=&quot;xs:string&quot; /&gt;
      &lt;xs:element ref=&quot;price&quot; /&gt;
   &lt;/xs:complexType&gt;
 &lt;/xs:element&gt;
</pre>
<p>Now, valid XML data is</p>

<pre> &lt;product&gt;
   &lt;name&gt;Ball&lt;/name&gt;
   &lt;euro&gt;12&lt;/euro&gt;
 &lt;/product&gt;
</pre>
<p>and</p>

<pre> &lt;product&gt;
   &lt;name&gt;Ball&lt;/name&gt;
   &lt;dollar&gt;6&lt;/dollar&gt;
 &lt;/product&gt;
</pre>
<p>The HASH repesentation is respectively</p>

<pre> product =&gt; {name =&gt; 'Ball', euro  =&gt; 12}
 product =&gt; {name =&gt; 'Ball', dollar =&gt; 6}
</pre>
<p><i>Wildcards via any and anyAttribute</i></p>
<p>The &quot;any&quot; and &quot;anyAttribute&quot; elements are referred to as &quot;wildcards&quot;: they specify (huge, generic) groups of elements and attributes which are accepted, instead of being explicit.</p>
<p>The author of this module advices <b>against the use of wildcards</b> in schemas: the purpose of schemas is to be <i>explicit</i> about the message in the interface, and that basic idea is simply thrown away by these wildcards. Let people cleanly extend the schema with inheritance! There is always a substitutionGroup alternative possible.</p>
<p>Because wildcards are not explicit about the types to expect, the &quot;XML::Compile&quot; module can not prepare for them at run-time. You need to go read the documentation and do some tricky manual work to get it to work.</p>
<p>Read about the processing of wildcards in the manual page for each of the back-ends (XML::Compile::Translate::Reader, XML::Compile::Translate::Writer, ...).</p>
<p><i>ComplexType with &quot;mixed&quot; attribute</i></p>
<p>[largely improved in 0.86, reader only] ComplexType and ComplexContent components can be declared with the &quot;&lt;mixed=&quot;true&quot;&quot;&gt; attribute. This implies that text is not limited to the content of containers, but may also be used inbetween elements. Usually, you will only find ignorable white-space between elements.</p>
<p>In this example, the &quot;a&quot; container is marked to be mixed: <br/> &lt;a&gt; before &lt;b&gt;2&lt;/b&gt; after &lt;/a&gt;</p>
<p>Each back-end has its own way of handling mixed elements. The compile(mixed_elements) currently only modifies the reader's behavior; the writer's capabilities are limited. See XML::Compile::Translate::Reader.</p>
<p><i>hexBinary and base64Binary</i></p>
<p>These are used to include images and such in an XML message. Usually, they are quite large with respect to the other elements. When you use SOAP, you may wish to use XML::Compile::XOP instead.</p>
<p>The element values which you need to pass for fields of these types is a binary BLOB, something Perl does not have. So, it is a string containing binary data but not specially marked that way.</p>
<p>If you need to store an integer in such a binary field, you first have to promote it into a BLOB (string) like this</p>

<pre>   { color =&gt; pack('N', $i) }          # writer
   my $i = unpack('N', $d-&gt;{color});   # reader
</pre>
<p>Module Geo::KML implemented a nice hook to avoid the explicit need for this &quot;pack&quot; and &quot;unpack&quot;. The KML schema designers liked colors to be written as &quot;ffc0c0c0&quot; and abused &quot;hexBinary&quot; for that purpose. The &quot;colorType&quot; fields in KML are treated as binary, but just represent an int. Have a look in that Geo::KML code if your schema has some of those tricks. Only available in Backpan, withdrawn from CPAN.</p> <h3>Schema hooks</h3>
<p>You can use hooks, for instance, to block processing parts of the message, to create work-arounds for schema bugs, or to extract more information during the process than done by default.</p>
<p><i>Defining hooks</i></p>
<p>Multiple hooks can active during the compilation process of a type, when compile() is called. During Schema translation, each of the hooks is checked for all types which are processed. When multiple hooks select the object to get a modified behavior, then all are evaluated in order of definition.</p>
<p>Defining a <b>global</b> hook (where HOOKDATA is the LIST of PAIRS with hook parameters, and HOOK a HASH with such HOOKDATA):</p>

<pre> my $schema = XML::Compile::Schema-&gt;new
  ( ...
  , hook  =&gt; HOOK
  , hooks =&gt; [ HOOK, HOOK ]
  );
 $schema-&gt;addHook(HOOKDATA | HOOK);
 $schema-&gt;addHooks(HOOK, HOOK, ...);
 my $wsdl   = XML::Compile::WSDL-&gt;new(...);
 $wsdl-&gt;addHook(HOOKDATA | HOOK);
</pre>
<p><b>local</b> hooks are only used for one reader or writer. They are evaluated before the global hooks.</p>

<pre> my $reader = $schema-&gt;compile(READER =&gt; $type
  , hook =&gt; HOOK, hooks =&gt; [ HOOK, HOOK, ...]);
</pre>
<p><b>. Example: of HOOKs:</b></p>

<pre> my $hook = { type    =&gt; '{my_ns}my_type'
            , before  =&gt; sub { ... }
            , action  =&gt; 'WRITER'
            };
 my $hook = { path    =&gt; qr/\(volume\)/
            , replace =&gt; 'SKIP'
            , action  =&gt; 'READER'
            };
 # path contains &quot;volume&quot; or id is 'aap' or id is 'noot'
 my $hook = { path    =&gt; qr/\bvolume\b/
            , id      =&gt; [ 'aap', 'noot' ]
            , before  =&gt; [ sub {...}, sub { ... } ]
            , after   =&gt; sub { ... }
            };
</pre>
<p><i>General syntax</i></p>
<p>Each hook has three kinds of parameters:</p>
<dl> 
<dt>. selectors</dt> 
 
<dt>. processors</dt> 
 
<dt>. action ('READER' or 'WRITER', defaults to both)</dt> 

</dl>
<p>Selectors define the schema component of which the processing is modified. When one of the selectors matches, the processing information for the hook is used. When no selector is specified, then the hook will be used on all elements.</p>
<p>Available selectors (see below for details on each of them):</p>
<dl> 
<dt>. type</dt> 
 
<dt>. extends</dt> 
 
<dt>. id</dt> 
 
<dt>. path</dt> 

</dl>
<p>As argument, you can specify one element as STRING, a regular expression to select multiple elements, or an ARRAY of STRINGs and REGEXes.</p>
<p>Next to where the hook is placed, we need to known what to do in the case: the hook contains processing information. When more than one hook matches, then all of these processors are called in order of hook definition. However, first the compile hooks are taken, and then the global hooks.</p>
<p>How the processing works exactly depends on the compiler back-end. There are major differences. Each of those manual-pages lists the specifics. The label tells us when the processing is initiated. Available labels are &quot;before&quot;, &quot;replace&quot;, and &quot;after&quot;.</p>
<p><i>Hooks on matching types</i></p>
<p>The &quot;type&quot; selector specifies a complexType of simpleType by name. Best is to base the selection on the full name, like &quot;{ns}type&quot;, which will avoid all kinds of name-space conflicts in the future. However, you may also specify only the &quot;local type&quot; (in any name-space). Any REGEX will be matched to the full type name. Be careful with the pattern archors.</p>
<p>If you use XML::Compile::Cache [release 0.90], then you can use &quot;prefix:type&quot; as type specification as well. You have to explicitly define prefix to namespace beforehand.</p>
<p><b>. Example: use of the type selector</b></p>

<pre> type =&gt; 'int'
 type =&gt; '{http://www.w3.org/2000/10/XMLSchema}int'
 type =&gt; qr/\}xml_/   # type start with xml_
 type =&gt; [ qw/int float/ ];
 use XML::Compile::Util qw/pack_type SCHEMA2000/;
 type =&gt; pack_type(SCHEMA2000, 'int')
 # with XML::Compile::Cache
 $schema-&gt;addPrefixes(xsd =&gt; SCHEMA2000);
 type =&gt; 'xsd:int'
</pre>
<p><b>. Example: type hook with XML::Compile::Cache</b></p>

<pre> use XML::Compile::Util qw/SCHEMA2001/;
 my $schemas = XML::Compile::Cache-&gt;new(...);
 $schemas-&gt;addPrefixes(xsd =&gt; SCHEMA2001, mine =&gt; 'http://somens');
 $schemas-&gt;addHook(type =&gt; 'xsd:int', ...);
 $schemas-&gt;addHook(type =&gt; 'mine:sometype', ...);
</pre>
<p><i>Hooks on extended type</i></p>
<p>[1.48] This hook will match all elements which use a type which is equal or based on the given type. In the schema, you will find extension and restriction constructs. You may only pass a single full type (no arrays of types or local names) per 'extend' hook.</p>
<p>Using a hooks on extended types is quite expensive for the compiler.</p>
<p>example:</p>

<pre> $schemas-&gt;addHook(extends =&gt; &quot;{ns}local&quot;, ...);
 $schemas-&gt;addHook(extends =&gt; 'mine:sometype', ...);  # need ::Cache
</pre>
<p><i>Hooks on matching ids</i></p>
<p>Matching based on IDs can reach more schema elements: some types are anonymous but still have an ID. Best is to base selection on the full ID name, like &quot;ns#id&quot;, to avoid all kinds of name-space conflicts in the future.</p>
<p><b>. Example: use of the ID selector</b></p>

<pre> # default schema types have id's with same name
 id =&gt; 'ABC'
 id =&gt; 'http://www.w3.org/2001/XMLSchema#int'
 id =&gt; qr/\#xml_/   # id which start with xml_
 id =&gt; [ qw/ABC fgh/ ];
 use XML::Compile::Util qw/pack_id SCHEMA2001/;
 id =&gt; pack_id(SCHEMA2001, 'ABC')
</pre>
<p><i>Hooks on matching paths</i></p>
<p>When you see error messages, you always see some representation of the path where the problem was discovered. You can use this path as selector, when you know what it is... BE WARNED, that the current structure of the path is not really consequent hence will be improved in one of the future releases, breaking backwards compatibility.</p> <h3>Typemaps</h3>
<p>Often, XML will be used in object oriented programs, where the facts which are transported in the XML message are attributes of Perl objects. Of course, you can always collect the data from each of the Objects into the required (huge) HASH manually, before triggering the reader or writer. As alternative, you can connect types in the XML schema with Perl objects and classes, which results in cleaner code.</p>
<p>You can also specify typemaps with new(typemap), <b>addTypemaps()</b>, and compile(typemap). Each type will only refer to the last map for that type. When an &quot;undef&quot; is given for a type, then the older definition will be cancelled. Examples of the three ways to specify typemaps:</p>

<pre>  my %map = ($x1 =&gt; $p1, $x2 =&gt; $p2);
  my $schema = XML::Compile::Schema-&gt;new(...., typemap =&gt; \%map);
  $schema-&gt;addTypemaps($x3 =&gt; $p3, $x4 =&gt; $p4, $x1 =&gt; undef);
  my $call = $schema-&gt;compile(READER =&gt; $type, typemap =&gt; \%map);
</pre>
<p>The latter only has effect for the type being compiled. The definitions are cumulative. In the second example, the $x1 gets disabled.</p>
<p>Objects can come in two shapes: either they do support the connection with XML::Compile (implementing two methods with predefined names), or they don't, in which case you will need to write a little wrapper.</p>

<pre>  use XML::Compile::Util qw/pack_type/;
  my $t1 = pack_type $myns, $mylocal;
  $schema-&gt;typemap($t1 =&gt; 'My::Perl::Class');
  $schema-&gt;typemap($t1 =&gt; $some_object);
  $schema-&gt;typemap($t1 =&gt; sub { ... });
</pre>
<p>The implementation of the READER and WRITER differs. In the READER case, the typemap is implemented as an 'after' hook which calls a &quot;fromXML&quot; method. The WRITER is a 'before' hook which calls a &quot;toXML&quot; method. See respectively the XML::Compile::Translate::Reader and XML::Compile::Translate::Writer.</p>
<p><i>Private variables in objects</i></p>
<p>When you design a new object, it is possible to store the information exactly like the corresponding XML type definition. The only thing the &quot;fromXML&quot; has to do, is bless the data-structure into its class:</p>

<pre>  $schema-&gt;typemap($xmltype =&gt; 'My::Perl::Class');
  package My::Perl::Class;
  sub fromXML { bless $_[1], $_[0] } # for READER
  sub toXML   { $_[0] }              # for WRITER
</pre>
<p>However... the object may also need so need some private variables. If you store them in the same HASH for your object, you will get &quot;unused tags&quot; warnings from the writer. To avoid that, choose one of the following alternatives:</p>

<pre>  # never complain about unused tags
  ::Schema-&gt;new(..., ignore_unused_tags =&gt; 1);
  # only complain about unused tags not matching regexp
  my $not_for_xml = qr/^[A-Z]/;  # my XML only has lower-case
  ::Schema-&gt;new(..., ignore_unused_tags =&gt; $not_for_xml);
  # only for one compiled WRITER (not used with READER)
  ::Schema-&gt;compile(..., ignore_unused_tags =&gt; 1);
  ::Schema-&gt;compile(..., ignore_unused_tags =&gt; $not_for_xml);
</pre>
<p><i>Typemap limitations</i></p>
<p>There are some things you need to know:</p>
<dl> 
<dt>.</dt> 
<dd>Many schemas define very complex types. These may often not translate cleanly into objects. You may need to create a typemap relation for some parent type. The CODE reference may be very useful in this case.</dd> 
<dt>.</dt> 
<dd>A same kind of problem appears when you have a list in your object, which often is not named in the schema.</dd>
</dl> <h3>Handling xsi:type</h3>
<p>[1.10] The &quot;xsi:type&quot; is an old-fashioned mechanism, and should be avoided! In this case, the schema does tell you that a certain element has a certrain type, but at run-time(!) that is changed. When an XML element has a &quot;xsi:type&quot; attribute, it tells you simply to have an extension of the original type. This whole mechanism does bite the &quot;compilation&quot; idea of XML::Compile... however with some help, it will work.</p>
<p>To make &quot;xsi:type&quot; work at run-time, you have to pass a table of which types you expect at compile-time. Example:</p>

<pre>  my %xsi_type_table =
    ( $base_type1 =&gt; [ $ext1_of_type1, $ext2_of_type2 ]
    , $base_type2 =&gt; [ $ext1_of_type2 ]
    );
  my $r = $schema-&gt;compile(READER =&gt; $type
    , xsi_type =&gt; \%xsi_type_table
    );
</pre>
<p>When your schema is an XML::Compile::Cache (version at least 0.93), your types look like &quot;prefix:local&quot;. With a plain XML::Compile::Schema, they will look like &quot;{namespace}local&quot;, typically produced with <b>XML::Compile::Util::pack_type()</b>.</p>
<p>When used in a reader, the resulting data-set will contain a &quot;XSI_TYPE&quot; key inbetween the facts which were taken from the element. The type is is long syntax &quot;{$ns}$type&quot;. See <b>XML::Compile::Util::unpack_type()</b></p>
<p>With the writer, you have to provide such an &quot;XSI_TYPE&quot; value or the element's base type will be used (and no &quot;xsi:type&quot; attribute created). This will probably cause warnings about unused tags. The type can be provided in full (see <b>XML::Compile::Util::pack_type()</b>) or [1.31] prefixed.</p>
<p>[1.25] then the value is not an ARRAY, but only the keyword &quot;AUTO&quot;, the parser will try to auto-detect all types which are valid alternatives. This currently only works for non-builtin types. The auto-detection might be slow and (because many schemas are broken) not produce a complete list. When debugging is enabled (&quot;use Log::Report mode =&gt; 3;&quot;) you will see to which list this AUTO gets expanded.</p>

<pre>  xsi_type =&gt; { $base_type =&gt; 'AUTO' }   # requires X::C v1.25
</pre>
<p>XML::Compile::Cache (since v1.01) makes using &quot;xsi:type&quot; easier. When you have a ::Cache based object (for instance a XML::Compile::WSDL11) you can simply say</p>

<pre>  $wsdl-&gt;addXsiType( $base_type =&gt; 'AUTO' )
</pre>
<p>Now, you do not need to pass the xsi table to each compilation call.</p> <h3>Key rewrite</h3>
<p>[improved with release 1.10] The standard practice is to use the localName of the XML elements as key in the Perl HASH; the key rewrite mechanism is used to change that, sometimes to separate elements which have the same localName within different name-spaces, or when an element and an attribute share a name (key rewrite is applied to elements AND attributes) in other cases just for fun or convenience.</p>
<p>Rewrite rules are interpreted at &quot;compile-time&quot;, which means that they <b>do not slow-down</b> the XML construction or deconstruction. The rules work the same for readers and writers, because they are applied to name found in the schema.</p>
<p>Key rewrite rules can be set during schema object initiation with new(key_rewrite) and to an existing schema object with <b>addKeyRewrite()</b>. These rules will be used in all calls to <b>compile()</b>.</p>
<p>Next, you can use compile(key_rewrite) to add rules which are only used for a single compilation. These are applied before the global rules. All rules will always be attempted, and the rulle will me applied to the result of the previous change.</p>
<p>The last defined rewrite rules will be applied first, with one major exception: the &quot;PREFIXED&quot; rules will be executed before any other rule.</p>
<p><i>key_rewrite via table</i></p>
<p>When a HASH is provided as rule, then the XML element name is looked-up. If found, the value is used as translated key.</p>
<p>First full name of the element is tried, and then the localName of the element. The full name can be created with <b>XML::Compile::Util::pack_type()</b> or by hand:</p>

<pre>  use XML::Compile::Util qw/pack_type/;
  my %table =
    ( pack_type($myns, 'el1') =&gt; 'nice_name1'
    , &quot;{$myns}el2&quot; =&gt; 'alsoNice'
    , el3          =&gt; 'in any namespace'
    );
  $schema-&gt;addKeyRewrite( \%table );
</pre>
<p><i>Rewrite via function</i></p>
<p>When a CODE reference is provided, it will get called for each key which is found in the schema. Passed are the name-space of the element and its local-name. Returned is the key, which may be the local-name or something else.</p>
<p>For instance, some people use capitals in element names and personally I do not like them:</p>

<pre>  sub dont_like_capitals($$)
  {   my ($ns, $local) = @_;
      lc $local;
  }
  $schema-&gt;addKeyRewrite( \&amp;dont_like_capitals );
</pre>
<p>for short:</p>

<pre>  my $schema = XML::Compile::Schema-&gt;new( ..., 
      key_rewrite =&gt; sub { lc $_[1] } );
</pre>
<p><i>key_rewrite when localNames collide</i></p>
<p>Let's start with an apology: we cannot auto-detect when these rewrite rules are needed, because the colliding keys are within the same HASH, but the processing is fragmented over various (sequence) blocks: the parser does not have the overview on which keys of the HASH are used for which elements.</p>
<p>The problem occurs when one complex type or substitutionGroup contains multiple elements with the same localName, but from different name-spaces. In the perl representation of the data, the name-spaces get ignored (to make the programmer's life simple) but that may cause these nasty conflicts.</p>
<p><i>Rewrite for convenience</i></p>
<p>In XML, we often see names like &quot;my-elem-name&quot;, which in Perl would be accessed as</p>

<pre>  $h-&gt;{'my-elem-name'}
</pre>
<p>In this case, you cannot leave-out the quotes in your perl code, which is quite inconvenient, because only 'barewords' can be used as keys unquoted. When you use option &quot;key_rewrite&quot; for <b>compile()</b> or <b>new()</b>, you could decide to map dashes onto underscores.</p>

<pre>  key_rewrite
     =&gt; sub { my ($ns, $local) = @_; $local =~ s/\-/_/g; $local }
  key_rewrite =&gt; sub { $_[1] =~ s/\-/_/g; $_[1] }
</pre>
<p>then &quot;my-elem-name&quot; in XML will get mapped onto &quot;my_elem_name&quot; in Perl, both in the READER as the WRITER. Be warned that the substitute command returns the success, not the modified value!</p>
<p><i>Pre-defined key_rewrite rules</i></p>
<dl> 
<dt>UNDERSCORES</dt> 
<dd>Replace dashes (-) with underscores (_).</dd> 
<dt>SIMPLIFIED</dt> 
<dd>Rewrite rule with the constant name (STRING) &quot;SIMPLIFIED&quot; will replace all dashes with underscores, translate capitals into lowercase, and remove all other characters which are none-bareword (if possible, I am too lazy to check)</dd> 
<dt>PREFIXED</dt> 
<dd>This requires a table for prefix to name-space translations, via compile(prefixes), which defines at least one non-empty (default) prefix. The keys which represent elements in any name-space which has a prefix defined will have that prefix and an underscore prepended. <p>Be warned that the name-spaces which you provide are used, not the once used in the schema. Example:</p>  <pre>  my $r = $schema-&gt;compile
    ( READER =&gt; $type
    , prefixes    =&gt; [ mine =&gt; $myns ]
    , key_rewrite =&gt; 'PREFIXED'
    );
  my $xml = $r-&gt;( &lt;&lt;__XML );
&lt;data xmlns=&quot;$myns&quot;&gt;&lt;x&gt;42&lt;/x&gt;&lt;/data&gt;
__XML
  print join ' =&gt; ', %$xml;    #   mine_x =&gt; 42
    </pre> </dd> 
<dt>PREFIXED(...)</dt> 
<dd>Like the previous, but now only use a selected sub-set of the available prefixes. This is particular useful in writers, when explicit prefixes are also used to beautify the output. <p>The prefixes are not checked against the prefix list, and may have surrounding blanks.</p>  <pre>  key_rewrite =&gt; 'PREFIXED(opt,sar)'
    </pre> <p>Above is equivalent to:</p>  <pre>  key_rewrite =&gt; [ 'PREFIXED(opt)', 'PREFIXED(sar)' ]
    </pre> <p>Special care is taken that the prefix will not be added twice. For instance, if the same prefix appears twice, or a &quot;PREFIXED&quot; rule is provided as well, then still only one prefix is added.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
