---
title: "XML::Compile::SOAP(3)"
name: "xml-compile-soap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap/"
description: "XML::Compile::SOAP – base-class for SOAP implementations"
---

<p>XML::Compile::SOAP – base-class for SOAP implementations</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP is extended by
   XML::Compile::SOAP11
   XML::Compile::SOAP12
</pre> <h2>SYNOPSIS</h2>
<pre><code> ** SOAP1.[12] and WSDL1.1 over HTTP
 # !!! The next steps are only required when you do not have
 # !!! a WSDL. See XML::Compile::WSDL11 if you have a WSDL.
 # !!! Without WSDL file, you need to do a lot manually
 use XML::Compile::SOAP11::Client;
 my $client = XML::Compile::SOAP11::Client-&gt;new;
 $client-&gt;schemas-&gt;importDefinitions(...);
 use XML::Compile::Util qw/pack_type/;
 my $h1el = pack_type $myns, $some_element;
 my $b1el = "{$myns}$other_element";  # same, less clean
 my $encode_query = $client-&gt;compileMessage
   ( 'SENDER'
   , style    =&gt; 'document'           # default
   , header   =&gt; [ h1 =&gt; $h1el ]
   , body     =&gt; [ b1 =&gt; $b1el ]
   , destination    =&gt; [ h1 =&gt; 'NEXT' ]
   , mustUnderstand =&gt; 'h1'
   );
 my $decode_response = $client-&gt;compileMessage
   ( 'RECEIVER'
   , header   =&gt; [ h2 =&gt; $h2el ]
   , body     =&gt; [ b2 =&gt; $b2el ]
   , faults   =&gt; [ ... ]
   );
 my $transport = XML::Compile::Transport::SOAPHTTP
    -&gt;new(address =&gt; $server);
 my $http = $transport-&gt;compileClient(action =&gt; ...);
 my @query    = (h1 =&gt; ..., b1 =&gt; ...);
 my $request  = $encode_query-&gt;(@query);
 my ($response, $trace) = $http-&gt;($request);
 my $answer   = $decode_response-&gt;($response);
 use Data::Dumper;
 warn Dumper $answer;     # discover a HASH with h2 and b2!
 if($answer-&gt;{Fault}) ... # when an error was reported
 # Simplify your life: combine above into one call
 # Also in this case: if you have a WSDL, this is created
 # for you.   $wsdl-&gt;compileClient('MyFirstCall');
 my $call   = $client-&gt;compileClient
   ( kind      =&gt; 'request-response'  # default
   , name      =&gt; 'MyFirstCall'
   , encode    =&gt; $encode_query
   , decode    =&gt; $decode_response
   , transport =&gt; $http
   );
 # !!! Usage, with or without WSDL file the same
 my $result = $call-&gt;(@query)          # SCALAR only the result
 print $result-&gt;{h2}-&gt;{...};
 print $result-&gt;{b2}-&gt;{...};
 my ($result, $trace) = $call-&gt;(...);  # LIST will show trace
 # $trace is an XML::Compile::SOAP::Trace object</code></pre><h2>DESCRIPTION</h2>
<p>This module handles the SOAP protocol. The first implementation is SOAP1.1 (<i>http://www.w3.org/TR/2000/NOTE-SOAP-20000508/</i>), which is still most often used. The SOAP1.2 definition (<i>http://www.w3.org/TR/soap12/</i>) is provided via the separate distribution XML::Compile::SOAP12.</p>
<p>Be aware that there are three kinds of SOAP:</p>
<dl> 
<dt>1.</dt> 
<dd>Document style (literal) SOAP, where there is a WSDL file which explicitly types all out-going and incoming messages. Very easy to use.</dd> 
<dt>2.</dt> 
<dd>RPC style SOAP literal. The body of the message has an extra element wrapper, but the content is also well defined.</dd> 
<dt>3.</dt> 
<dd>RPC style SOAP encoded. The sent data is nowhere described formally. The data is constructed in some ad-hoc way.</dd>
</dl>
<p>Don't forget to have a look at the examples in the <i>examples/</i> directory included in the distribution.</p>
<p>Please support my development work by submitting bug-reports, patches and (if available) a donation.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new SOAP object. You have to instantiate either the SOAP11 or SOAP12 sub-class of this, because there are quite some differences (which can be hidden for you)  <pre> -Option    --Default
  media_type  application/soap+xml
  schemas     created internally
    </pre> </dd>
</dl> <dl> 
<dt>media_type =&gt; MIMETYPE</dt> 
 
<dt>schemas =&gt; &quot;XML::Compile::Cache&quot; object</dt> 
<dd>Use this when you have already processed some schema definitions. Otherwise, you can add schemas later with &quot;$soap-&gt;schemas-&gt;importDefinitions()&quot; The Cache object must have &quot;any_element&quot; and &quot;any_attribute&quot; set to 'ATTEMPT'</dd>
</dl> 
<dl> 
<dt>XML::Compile::SOAP-&gt;<b>register</b>($uri, $envns)</dt> 
<dd>Declare an operation type, being an (WSDL specific) $uri and envelope namespace.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>mediaType</b>()</dt> 
 
<dt>$obj-&gt;<b>schemas</b>()</dt> 
<dd>Returns the XML::Compile::Cache object which contains the knowledge about the types.</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 

</dl> <h3>Single message</h3>
<dl> 
<dt>$obj-&gt;<b>compileMessage</b>( &lt;'SENDER'|'RECEIVER'&gt;, %options )</dt> 
<dd>The payload is defined explicitly, where all headers and bodies are described in detail. When you have a WSDL file, these ENTRIES are generated automatically, but can be modified and extended (WSDL files are often incomplete) <p>To make your life easy, the ENTRIES use a label (a free to choose key, the <i>part name</i> in WSDL terminology), to ease relation of your data with the type where it belongs to. The element of an entry (the value) is defined as an &quot;any&quot; element in the schema, and therefore you will need to explicitly specify the element to be processed.</p> <p>As %options, you can specify any listed here, but also anything which is accepted by <b>XML::Compile::Schema::compile()</b>, like &quot;sloppy_integers =&gt; 1&quot; and hooks. These are applied to all header and body elements (not to the SOAP wrappers)</p>  <pre> -Option        --Default
  body            []
  destination     []
  faults          []
  header          undef
  mustUnderstand  []
  procedure       undef
  role            ULTIMATE
  roles           []
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; ENTRIES|HASH</dt> 
<dd>ARRAY of PAIRS, defining a nice LABEL (free of choice but unique, also w.r.t. the header and fault ENTRIES) and an element type name or CODE reference. The LABEL will appear in the Perl HASH only, to be able to refer to a body element in a simple way.</dd> 
<dt>destination =&gt; ARRAY-OF-PAIRS</dt> 
<dd>Writers only. Indicate who the target of the header entry is. By default, the end-point is the destination of each header element. <p>The ARRAY contains a LIST of key-value pairs, specifying an entry label followed by an <i>actor</i> (soap1.1) or <i>role</i> (soap1.2) URI. You may use the predefined actors/roles, like 'NEXT'. See <b>roleURI()</b> and <b>roleAbbreviation()</b>.</p> </dd> 
<dt>faults =&gt; ENTRIES|HASH</dt> 
<dd>The SOAP1.1 and SOAP1.2 protocols define fault entries in the answer. Both have a location to add your own additional information: the type(-processor) is to specified here, but the returned information structure is larger and differs per SOAP implementation.</dd> 
<dt>header =&gt; ENTRIES|HASH</dt> 
<dd>ARRAY of PAIRS, defining a nice LABEL (free of choice but unique) and an element type name. The LABEL will appear in the Perl HASH, to refer to the element in a simple way. <p>The element type is used to construct a reader or writer. You may also create your own reader or writer, and then pass a compatible CODE reference.</p> </dd> 
<dt>mustUnderstand =&gt; STRING|ARRAY-OF-STRING</dt> 
<dd>Writers only. The specified header entry labels specify which elements must be understood by the destination. These elements will get the &quot;mustUnderstand&quot; attribute set to 1 (soap1.1) or &quot;true&quot; (soap1.2).</dd> 
<dt>procedure =&gt; TYPE</dt> 
<dd>Required in rpc style, when there is no &quot;body&quot; which contains the procedure name (when the RPC info does not come from a WSDL)</dd> 
<dt>role =&gt; URI|ARRAY-OF-URI</dt> 
<dd>Readers only. One or more URIs, specifying the role(s) you application has in the process. Only when your role contains &quot;ULTIMATE&quot;, the body is parsed. Otherwise, the body is returned as uninterpreted XML tree. You should not use the role &quot;NEXT&quot;, because every intermediate node is a &quot;NEXT&quot;. <p>All understood headers are parsed when the &quot;actor&quot; (soap1.1) or &quot;role&quot; (soap1.2) attribute address the specified URI. When other headers emerge which are not understood but carry the &quot;mustUnderstood&quot; attribute, an fault is returned automatically. In that case, the call to the compiled subroutine will return &quot;undef&quot;.</p> </dd> 
<dt>roles =&gt; ARRAY-OF-URI</dt> 
<dd>Alternative for option &quot;role&quot;</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>messageStructure</b>($xml)</dt> 
 
<dt>XML::Compile::SOAP-&gt;<b>messageStructure</b>($xml)</dt> 
<dd>Returns a HASH with some collected information from a complete SOAP message (XML::LibXML::Document or XML::LibXML::Element). Currenty, the HASH contains a &quot;header&quot; and a &quot;body&quot; key, with each an ARRAY of element names which where found in the header resp. body.</dd>
</dl> <h3>Helpers</h3> <h3>Transcoding</h3>
<dl> 
<dt>$obj-&gt;<b>replyMustUnderstandFault</b>($type)</dt> 
<dd>Produce an error structure to be returned to the sender.</dd> 
<dt>$obj-&gt;<b>roleAbbreviation</b>($uri)</dt> 
<dd>Translate a role $uri into a simple string, if predefined. See <b>roleURI()</b>.</dd> 
<dt>$obj-&gt;<b>roleURI</b>($uri|STRING)</dt> 
<dd>Translates actor/role/destination abbreviations into URIs. Various SOAP protocol versions have different pre-defined STRINGs, which can be abbreviated for readibility. Returns the unmodified $uri in all other cases. <p>SOAP11 only defines &quot;NEXT&quot;. SOAP12 defines &quot;NEXT&quot;, &quot;NONE&quot;, and &quot;ULTIMATE&quot;.</p> </dd>
</dl> <h2>DETAILS</h2> <h3>SOAP introduction</h3>
<p>Although the specifications of SOAP1.1 and WSDL1.1 are thin, the number of special constructs are many. And, of course, all are poorly documented. SOAP 1.2 has a much better specification, but is not used a lot. I have not seen WSDL2 in real life.</p>
<p>WSDL defines two kinds of messages: <b>document</b> style SOAP and <b>rpc</b> style SOAP. In document style SOAP, the messages are described in great detail in the WSDL: the message components are all defined in Schema's. The worst things you can (will) encounter are &quot;any&quot; schema elements which require additional manual processing.</p>
<p>&quot;RPC Literal&quot; behaves very much the same way as document style soap, but has one extra wrapper inside the Body of the message.</p>
<p>&quot;Encoded SOAP-RPC&quot;, however, is a very different ball-game. It is simple to use with strongly typed languages, to exchange data when you create both the client software and the server software. You can simply autogenerate the data encoding. Clients written by third parties have to find the documentation on how to use the encoded RPC call in some other way... in text, if they are lucky; the WSDL file does not contain the prototype of the procedures, but that doesn't mean that they are free-format.</p>
<p><b>Encoded RPC</b> messages are shaped to the procedures which are being called on the server. The body of the sent message contains the ordered list of parameters to be passed as 'in' and 'in/out' values to the remote procedure. The body of the returned message lists the result value of the procedure, followed by the ordered 'out' and 'in/out' parameters.</p> <h3>Supported servers</h3>
<p>Only the commercial hype speaks about SOAP in very positive words. However, the &quot;industry quality&quot; of these modern &quot;technologies&quot; clearly demonstrates the lack of education and experience most programmers and designers have. This is clearly visible in many, many bugs you will encounter when working with schemas and WSDLs.</p>
<p>Interoperability of SOAP clients and servers is more &quot;trial and error&quot; and &quot;manually fixing&quot; than it should be. For instance, a server may report internal server errors back to the client... but a WSDL does not tell you which namespace/schema is used for these errors. Both BEA and SharePoint servers produce illegal SOAP responses! It is a sad story.</p>
<p>To be able to install some fixes, you can specify a server type via XML::Compile::SOAP::Operation::new(server_type), XML::Compile::WSDL11::new(server_type), or [3.06] XML::Compile::WSDL11::operations(server_type).</p>
<p>The following server types are currently understood:</p>
<ul> <li>&quot;BEA&quot;, Oracle</li> <li>&quot;SharePoint&quot;, MicroSoft</li> <li>&quot;XML::Compile::Daemon&quot;</li>
</ul>
<p>Examples:</p>

<pre>  my $wsdl = XML::Compile::WSDL11-&gt;new($wsdlfn, server_type =&gt; 'SharePoint');
  my $op   = XML::Compile::SOAP11::Operation-&gt;new(..., server_type =&gt; 'BEA');
  my @op   = XML::Compile::WSDL11-&gt;operations(server_type =&gt; 'SharePoint')
</pre>
<p>[3.17] <b>Be warned:</b> the licenses of some server_type schema's are unknown or unclear. At least, they touch commercial products hence can better not be released in a (Debian) Linux distribution, even not as non-free. Therefore, you need to install XML::Compile::Licensed from CPAN yourself.</p> <h3>Naming types and elements</h3>
<p>XML uses namespaces: URIs which are used as constants, grouping a set of type and element definitions. By using name-spaces, you can avoid name clashes, which have frustrated many projects in the past when they grew over a certain size... at a certain size, it becomes too hard to think of good distinguishable names. In such case, you must be happy when you can place those names in a context, and use the same naming in separate contexts without confusion.</p>
<p>That being said: XML supports both namespace- and non-namespace elements and schema's; and of cause many mixed cases. It is by far preferred to use namespace schemas only. In a schema XSD file, look for the &quot;targetNamespace&quot; attribute of the &quot;schema&quot; element: if present, it uses namespaces.</p>
<p>In XML data, it is seen as a hassle to write the full length of the URI each time that a namespace is addressed. For this reason, prefixes are used as abbreviations for the namespace URI. In programs, you can simply assign short variable names to long URIs, so we do not need that trick.</p>
<p>Within your program, you use</p>

<pre>  $MYNS = 'long URI of namespace';
  ... $type =&gt; &quot;{$MYNS}typename&quot; ...
</pre>
<p>or nicer</p>

<pre>  use XML::Compile::Util qw/pack_type/;
  use constant MYNS =&gt; 'some uri';
  ... $type =&gt; pack_type(MYNS, 'typename') ...
</pre>
<p>The XML::Compile::Util module provides a helpful methods and constants, as does the XML::Compile::SOAP::Util.</p> <h3>Client and Server implementations</h3>
<p>To learn how to create clients in SOAP, read the DETAILS section in XML::Compile::SOAP::Client. The client implementation is platform independent.</p>
<p>Servers can be created with the external XML::Compile::SOAP::Daemon distribution. Those servers are based on Net::Server. Can be used to create a test-server in a few minutes... or production server.</p>
<p>Don't forget to have a look at the examples in the <i>examples/</i> directory included in the distribution.</p> <h3>Use of wildcards (any and anyAttribute)</h3>
<p>Start reading about wildcards in XML::Compile. When you receive a message which contains &quot;ANY&quot; elements, an attempt will be made to decode it automatically. Sending messages which contain &quot;ANY&quot; fields is harder... you may try hooks or something more along these lines:</p>

<pre>   my $doc = XML::LibXML::Document-&gt;new('1.0', 'UTF-8');
   my $type    = pack_type $ns, $local;
   my $node    = $wsdl-&gt;writer($type)-&gt;($doc, $value);
   my $message = { ..., $type =&gt; $node };
   my $call = $wsdl-&gt;compileClient('myOpToCall');
   my ($answer, $trace) = $call-&gt;(_doc =&gt; $doc, message =&gt; $message);
</pre>
<p>Here, $type is the type of the element which needs to be filled in on a spot where the schema defines an &quot;ANY&quot; element. You need to include the full typename as key in the HASH (on the right spot) and a fully prepared $node, an XML::LibXML::Element, as the value.</p>
<p>You see that the $doc which is created to produce the special node in the message is also passed to the $call. The call produces the message which is sent and needs to use the same document object as the node inside it. The chances are that when you forget to pass the $doc it still works... but you may get into characterset problems and such.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
