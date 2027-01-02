---
title: "XML::Compile::Translate(3)"
name: "xml-compile-translate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-translate/"
description: "XML::Compile::Translate – create an XML data parser"
---

<p>XML::Compile::Translate – create an XML data parser</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Translate is extended by
   XML::Compile::Translate::Reader
   XML::Compile::Translate::Template
   XML::Compile::Translate::Writer
</pre> <h2>SYNOPSIS</h2>
<pre><code> # for internal use only
 my $code = XML::Compile::Translate-&gt;compile(...);</code></pre><h2>DESCRIPTION</h2>
<p>This module converts a schema type definition into a code reference which can be used to interpret a schema. The sole public function in this package is <b>compile()</b>, and is called by <b>XML::Compile::Schema::compile()</b>, which does a lot of set-ups. Please do not try to use this package directly!</p>
<p>The code in this package interprets schemas; it understands, for instance, how complexType definitions work. Then, when the schema syntax is decoded, it will knot the pieces together into one CODE reference which can be used in the main user program.</p> <h3>Unsupported features</h3>
<p>This implementation is work in progress, but by far most structures in W3C schemas are implemented (and tested!).</p>
<p>Missing are <br/> schema noNamespaceSchemaLocation <br/> any ##local <br/> anyAttribute ##local</p>
<p>Some things do not work in schemas anyway: &quot;import&quot;, &quot;include&quot;. They only work if everyone always has a working connection to internet. You have to require them manually. Include also does work, because it does not use namespaces. (see <b>XML::Compile::Schema::importDefinitions()</b>)</p>
<p>Ignored, because not for our purpose is the search optimization information: &quot;key, unique, keyref, selector, field&quot;, and de schema documentation: &quot;notation, annotation&quot;. Compile the schema schema itself to interpret the message if you need them.</p>
<p>A few nuts are still to crack: <br/> openContent <br/> facets on dates and base64Binary <br/> final is not protected</p>
<p>Of course, the latter list is all fixed in next release ;-) See chapter &quot;DETAILS&quot; for more on how the tune the translator.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>new</b>($translator, %options)</dt> 
<dd>The %options are described in <b>XML::Compile::Schema::compile()</b>. Those descriptions will probably move here, eventually.  <pre> -Option--Default
  nss     &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>nss =&gt; XML::Compile::Schema::NameSpaces</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>register</b>($name)</dt> 
 
<dt>XML::Compile::Translate-&gt;<b>register</b>($name)</dt> 
<dd>Register a new back-end. <p>example:</p>  <pre> use XML::Compile::Translate::SomeBackend;
 XML::Compile::Translate::SomeBackend-&gt;register('SomeNAME');
 my $coderef = $schemas-&gt;compile('SomeNAME' =&gt; ...);
    </pre> </dd>
</dl> <h3>Attributes</h3> <h3>Handlers</h3>
<dl> 
<dt>XML::Compile::Translate-&gt;<b>compile</b>($element|$attribute|$type, %options)</dt> 
<dd>Do not call this function yourself, but use <b>XML::Compile::Schema::compile()</b> (or wrappers around that). <p>This function returns a CODE reference, which can translate between Perl datastructures and XML, based on a schema. Before this method is called is the schema already translated into a table of types.</p> </dd>
</dl> <h2>DETAILS</h2> <h3>Translator options</h3>
<p><i>performance optimization</i></p>
<p>The <b>XML::Compile::Schema::compile()</b> method (and wrappers) defines a set options to improve performance or usability. These options are translated into the executed code: compile time, not run-time!</p>
<p>The following options with their implications:</p>
<dl> 
<dt>sloppy_integers BOOLEAN</dt> 
<dd>The &quot;integer&quot; type, as defined by the schema built-in specification, accepts really huge values. Also the derived types, like &quot;nonNegativeInteger&quot; can contain much larger values than Perl's internal &quot;long&quot;. Therefore, the module will start to use Math::BigInt for these types if needed. <p>However, in most cases, people design &quot;integer&quot; where an &quot;int&quot; suffices. The use of big-int values comes with heigh performance costs. Set this option to &quot;true&quot; when you are sure that ALL USES of &quot;integer&quot; in the scheme will fit into signed longs (are between -2147483648 and 2147483647 inclusive)</p> <p>If you do not want limit the number-space, you can safely add <br/> use Math::BigInt try =&gt; 'GMP' to the top of your main program, and install Math::BigInt::GMP. Then, a C library will do the work, much faster than the Perl implementation.</p> </dd> 
<dt>sloppy_floats BOOLEAN</dt> 
<dd>The float types of XML are all quite big, and may be NaN, INF, and -INF. Perl's normal floats do not, and therefore Math::BigFloat is used. This, however, is slow. <p>When this option is true, your application will crash on any value which is not understood by Perl's internal float implementation... but run much faster.</p> </dd> 
<dt>check_values BOOLEAN</dt> 
<dd>Check the validity of the values, before parsing them. This will report errors for the reader, instead of crashes. The writer will not produce invalid data.</dd> 
<dt>check_occurs BOOLEAN</dt> 
<dd>Checking whether the number of occurrences for an item are between &quot;minOccurs&quot; and &quot;maxOccurs&quot; (implied for &quot;all&quot;, &quot;sequence&quot;, and &quot;choice&quot; or explicitly specified) takes time. Of course, in cases errors must be handled. When this option is set to &quot;false&quot;, only distinction between single and array elements is made.</dd> 
<dt>ignore_facets BOOLEAN</dt> 
<dd>Facets limit field content in the restriction block of a simpleType. When this option is &quot;true&quot;, no checks are performed on the values. In some cases, this may cause problems: especially with whiteSpace and digits of floats. However, you may be able to control this yourself. In most cases, luck even plays a part in this. Less checks means a better performance. <p>Simple type restrictions are not implemented by other XML perl modules. When the schema is nicely detailed, this will give extra security.</p> </dd> 
<dt>validation BOOLEAN</dt> 
<dd>When used, it overrules the above &quot;check_values&quot;, &quot;check_occurs&quot;, and &quot;ignore_facets&quot; options. A true value enables all checks, a false value will disable them all. Of course, the latter is the fastest but also less secure: your program will need to validate the values in some other way. <p>XML::LibXML has its own validate method, but I have not yet seen any performance figures on that. If you use it, however, it is of course a good idea to turn XML::Compile's validation off.</p> </dd>
</dl>
<p><i>qualified XML</i></p>
<p>The produced XML may not use the name-spaces as defined by the schemas, just to simplify the input and output. The structural definition of the schemas is still in-tact, but name-space collission may appear.</p>
<p>Per schema, it can be specified whether the elements and attributes defined in-there need to be used qualified (with prefix) or not. This can cause horrible output when within an unqualified schema elements are used from another schema which is qualified.</p>
<p>The suggested solution in articles about the subject is to provide people with both a schema which is qualified as one which is not. Perl is known to be blunt in its approach: we simply define a flag which can force one of both on all schemas together, using &quot;elements_qualified&quot; and &quot;attributes_qualified&quot;. May people and applications do not understand name-spaces sufficiently, and these options may make your day!</p>
<p><i>Name-spaces</i></p>
<p>The translator does respect name-spaces, but not all senders and receivers of XML are name-space capable. Therefore, you have some options to interfere.</p>
<dl> 
<dt>prefixes HASH|ARRAY-of-PAIRS</dt> 
<dd>The translator will create XML elements (WRITER) which use name-spaces, based on its own name-space/prefix mapping administration. This is needed because the XML tree is created bottom-up, where XML::LibXML namespace management can only handle this top-down. <p>When your pass your own HASH as argument, you can explicitly specify the prefixes you like to be used for which name-space. Found name-spaces will be added to the HASH, as well the use count. When a new name-space URI is discovered, an attempt is made to use the prefix as found in the schema. Prefix collisions are actively avoided: when two URIs want the same prefix, a sequence number is added to one of them which makes it unique.</p> <p>The HASH structure looks like this:</p>  <pre>  my %namespaces =
    ( myns =&gt; { uri =&gt; 'myns', prefix =&gt; 'mypref', used =&gt; 1}
    , ...  =&gt; { uri =&gt; ... }
    );
  my $make = $schema-&gt;compile
    ( WRITER =&gt; ...
    , prefixes =&gt; \%namespaces
    );
  # share the same namespace defs with another component
  my $other = $schema-&gt;compile
    ( WRITER =&gt; ...
    , prefixes =&gt; \%namespaces
    );
    </pre> <p>When used is specified and larger than 0, then the namespace will appear in the top-level output element (unless &quot;include_namespaces&quot; is false).</p> <p>Initializing using an ARRAY is a little simpler:</p>  <pre> prefixes =&gt; [ mypref =&gt; 'myns', ... =&gt; ... ];
    </pre> <p>However, be warned that this does not work well with a false value for &quot;include_namespaces&quot;: detected namespaces are added to an internal HASH now, which is not returned; that information is lost. You will need to know each used namespace beforehand.</p> </dd> 
<dt>include_namespaces BOOLEAN|CODE</dt> 
<dd>When true and WRITER, the top level returned XML element will contain the prefix definitions. Only name-spaces which are actually used will be included (a count is kept by the translator). It may very well list name-spaces which are not in the actual output because the fields which require them are not included for there is not value for those fields. <p>If you like to combine XML output from separate translated parts (for instance in case of generating SOAP), you may want to delay the inclusion of name-spaces until a higher level of the XML hierarchy which is produced later.</p> <p>When a CODE reference is passed, it will be called for each used namespace, with the uri and prefix as parameters. Only when the CODE returns true, the namespace declaration will be included.</p> <p>When the compilation produces an attribute, then this option cannot be used.</p> </dd> 
<dt>namespace_reset BOOLEAN</dt> 
<dd>You can pass the same HASH to a next call to a reader or writer to get consistent name-space usage. However, when &quot;include_namespaces&quot; is used, you may get ghost name-space listings. This option will reset the counts on all defined name-spaces.</dd> 
<dt>use_default_namespace BOOLEAN (added in release 0.57)</dt> 
<dd>When a true value, the blank prefix will be used for the first namespace URI which requires a auto-generated prefix. However, in quite some environments, people mix horrible non-namespace qualified elements with nice namespace qualified elements. In such situations, namespace the qualified-but-default prefix (i.e., no prefix) is confusing. Therefore, the option defaults to false: do not use the invisible prefix. <p>You may explicitly specify a blank prefix with &quot;prefixes&quot;, which will be used when applicable.</p> </dd> 
<dt>block_namespace NAMESPACE|TYPE|HASH|CODE|ARRAY</dt> 
<dd>[1.06] Available on global scale via XML::Compile::Schema::new(block_namespace) or <b>XML::Compile::Schema::blockNamespace()</b>, and for a single compiled instance via XML::Compile::Schema::compile(block_namespace). <p>Some schemas include other schemas which you do not need. For instance, the other schema is only used in rare cases, or the other schema defines deprecated types and elements. Of course, you can simply not load those schemas... however: the main schema may refer to those types and elements you do not need. So, with this option, you can make the compilation to ignore whole namespaces and specific elements or types.</p> <p>The NAMESPACE is a uri, which will disable use of any element or type defined in that space. You may also provide a specific full $type (toplevel element or type name). You may also give an LIST or ARRAY of these, but then a HASH is much more suitable: with linear lookup time.</p> <p>When you provide a CODE reference, it will be called for each type and element to be judged. Passed are $type, $ns, $local, and $path. The &quot;$ns/$local&quot; is the decomposition of $type. When the CODE returns &quot;undef&quot;, then it is undecisive, letting other rules decide. When it returns 0, then the thing will not be blocked (whatever the other rules decide). In other cases, the thing will not be used.</p>  <pre>  # block a whole namespace
  $schema-&gt;blockNamespace(&quot;http://xyz.example.com&quot;);
  # block only a single element or typedef
  $schema-&gt;blockNamespace(&quot;{http://xyz.example.com}buggy&quot;);
  # block $ns1 and $type1, unblock $ns2
  $schema-&gt;blockNamespace( {$ns1 =&gt; 1, $ns2 =&gt; 0, $type1 =&gt; 1} );
  $schema-&gt;blockNamespace($ns1, $type1);
  $schema-&gt;compile(..., block_namespace =&gt; [$ns1, $type1]);
  $schema-&gt;new(..., block_namespace =&gt; [$ns1, $type1]);
  # very flexible
  sub want_block($$$$) ( my ($type,$ns,$local,$path) = @_; undef}
  $schema-&gt;blockNamespace(\&amp;want_block);
    </pre> <p>It is very well possible that the blocking of some namespaces breaks the validness of messages: when those elements are required but set to be ignored. There is no way to detect this, on the moment.</p> </dd>
</dl>
<p><i>Wildcards handlers</i></p>
<p>Wildcards are a serious complication: the &quot;any&quot; and &quot;anyAttribute&quot; entities do not describe exactly what can be found, which seriously hinders the quality of validation and the preparation of XML::Compile. Therefore, if you use them then you need to process that parts of XML yourself. See the various backends on how to create or process these elements.</p>
<p>Automatic decoding is problematic: you do not know what to expect, so cannot prepare for these data-structures compile-time. However, XML::Compile::Cache offers a way out: you can declare the handlers for these &quot;any&quot; components and therewith be prepared for them. With XML::Compile::Cache::new(allow_undeclared), you can permit run-time compilation of the found components.</p>
<dl> 
<dt>any_element CODE|'TAKE_ALL'|'SKIP_ALL'</dt> 
<dd>[0.89] This will be called when the type definition contains an &quot;any&quot; definition, after processing the other element components. By default, all &quot;any&quot; specifications will be ignored.</dd> 
<dt>any_attribute CODE|'TAKE_ALL'|'SKIP_ALL'</dt> 
<dd>[0.89] This will be called when the type definitions contains an &quot;anyAttribute&quot; definition, after processing the other attributes. By default, all &quot;anyAttribute&quot; specifications will be ignored.</dd> 
<dt>any_type CODE</dt> 
<dd>[1.07] Called for processing an &quot;xsd:anyType&quot; element. Currently only supported for the reader. By default, it returns a string when the element does not contains sub-elements, otherwise the XML node.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
