---
title: "XML::Compile::SOAP::Client(3)"
name: "xml-compile-soap-client"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-client/"
description: "XML::Compile::SOAP::Client – SOAP message initiators"
---

<p>XML::Compile::SOAP::Client – SOAP message initiators</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP::Client is extended by
   XML::Compile::SOAP11::Client
   XML::Compile::SOAP12::Client
</pre> <h2>SYNOPSIS</h2>
<pre><code> # never used directly, only via XML::Compile::SOAP1[12]::Client</code></pre><h2>DESCRIPTION</h2>
<p>This class defines the methods that each client side of the SOAP message exchange protocols must implement.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<p>This object can not be instantiated, but is only used as secundary base class. The primary must contain the &quot;new&quot;.</p> <h3>Handlers</h3>
<dl> 
<dt>$obj-&gt;<b>compileClient</b>(%options)</dt> 
<dd> <pre> -Option   --Default
  async      &lt;false&gt;
  decode     &lt;required&gt;
  encode     &lt;required&gt;
  kind       request-response
  name       &lt;undef&gt;
  soap       'SOAP11'
  transport  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>async =&gt; BOOLEAN</dt> 
<dd>If true, a whole different code-reference is returned. Each time it is called, the call will be made but the function returns immediately. As additional parameter to the call, you must provide a &quot;_callback&quot; parameter which is a code-reference which will handle the result.</dd> 
<dt>decode =&gt; CODE</dt> 
<dd>The CODE reference is produced by <b>XML::Compile::SOAP::compileMessage()</b>, and must be a RECEIVER: translate a SOAP message into Perl data. Even in one-way operation, this decode should be provided: some servers may pass back some XML in case of errors.</dd> 
<dt>encode =&gt; CODE</dt> 
<dd>The CODE reference is produced by <b>XML::Compile::SOAP::compileMessage()</b>, and must be a SENDER: translates Perl data structures into the SOAP message in XML.</dd> 
<dt>kind =&gt; STRING</dt> 
<dd>Which kind of client is this. WSDL11 defines four kinds of client-server interaction. Only &quot;request-response&quot; (the default) and &quot;one-way&quot; are currently supported.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>soap =&gt; OBJECT|'SOAP11'|'SOAP12'</dt> 
<dd>When the transport parameter is an object, this is used to wrap the SOAP content according to the matching transporter regulation.</dd> 
<dt>transport =&gt; CODE|OBJECT</dt> 
<dd>The CODE reference is produced by an extensions of <b>XML::Compile::Transport::compileClient()</b> (usually <b>XML::Compile::Transport::SOAPHTTP::compileClient()</b>. <p>If you pass a XML::Compile::Transport::SOAPHTTP object, the compileClient will be called for you. This is possible in case you do not have any configuration options to pass with the <b>compileClient()</b>.</p> </dd>
</dl> <p>example:</p>
<p>Normal call:</p>

<pre>   my $call = $wsdl-&gt;compileClient('myOp');
   my ($answer, $trace) = $call-&gt;(@params);
   #do something with $answer
</pre>
<p>Async call:</p>

<pre>   my $call = $wsdl-&gt;compileClient('myOp', async =&gt; 1);
   sub cb
   {  my ($answer, $trace) = @_;
      #do something with $answer
   };
   $call-&gt;(@params, _callback =&gt; \&amp;cb);
</pre> <h2>DETAILS</h2> <h3>Client side SOAP</h3>
<p><i>Calling the server (Document style)</i></p>
<p>First, you compile the call either via a WSDL file (see XML::Compile::WSDL11), or in a few manual steps (which are described in the next section). In either way, you end-up with a CODE references which can be called multiple times.</p>

<pre>    # compile once
    my $call   = $soap-&gt;compileClient(...);
    # and call often
    my $answer = $call-&gt;(%request);  # list of pairs
    my $answer = $call-&gt;(\%request); # same, but HASH
    my $answer = $call-&gt;(\%request, 'UTF-8');  # same
    # or with trace details, see XML::Compile::SOAP::Trace
    my ($answer, $trace) = $call-&gt;...
</pre>
<p>But what is the structure of %request and $answer? Well, there are various syntaxes possible: from structurally perfect, to user-friendly.</p>
<p>First, find out which data structures can be present: when you compiled your messages explicitly, you have picked your own names. When the call was initiated from a WSDL file, then you have to find the names of the message parts which can be used: the part names for header blocks, body blocks, headerfaults, and (body) faults. Do not worry to much, you will get (hopefully understandable) run-time error messages when the structure is incorrect.</p>
<p>Let's say that the WSDL defines this (ignoring all name-space issues)</p>

<pre> &lt;definitions xmlns:xx=&quot;MYNS&quot;
   &lt;message name=&quot;GetLastTradePriceInput&quot;&gt;
    &lt;part name=&quot;count&quot; type=&quot;int&quot; /&gt;
    &lt;part name=&quot;request&quot; element=&quot;xx:TradePriceRequest&quot;/&gt;
   &lt;/message&gt;
   &lt;message name=&quot;GetLastTradePriceOutput&quot;&gt;
    &lt;part name=&quot;answer&quot; element=&quot;xx:TradePrice&quot;/&gt;
   &lt;/message&gt;
   &lt;binding
    &lt;operation
     &lt;input&gt;
      &lt;soap:header message=&quot;GetLastTradePriceInput&quot; part=&quot;count&quot;
      &lt;soap:body message=&quot;GetLastTradePriceInput&quot; parts=&quot;request&quot;
     &lt;output&gt;
      &lt;soap:body message=&quot;GetLastTradePriceOutput&quot;
</pre>
<p>The input message needs explicitly named parts in this case, where the output message simply uses all defined in the body. So, the input message has one header part &quot;count&quot;, and one body part &quot;request&quot;. The output message only has one part named &quot;answer&quot;, which is all defined for the message and therefore its name can be omitted.</p>
<p>Then, the definitions of the blocks:</p>

<pre> &lt;schema targetNamespace=&quot;MYNS&quot;
   &lt;element name=&quot;TradePriceRequest&quot;&gt;
    &lt;complexType&gt;
     &lt;all&gt;
      &lt;element name=&quot;tickerSymbol&quot; type=&quot;string&quot;/&gt;
   &lt;element name=&quot;TradePrice&quot;&gt;
    &lt;complexType&gt;
     &lt;all&gt;
      &lt;element name=&quot;price&quot; type=&quot;float&quot;/&gt;
 &lt;/schema&gt;
</pre>
<p>Now, calling the compiled function can be done like this:</p>

<pre>  my $got
     = $call-&gt;(  count =&gt; 5, request =&gt; {tickerSymbol =&gt; 'IBM'}  );
     = $call-&gt;({ count =&gt; 5, request =&gt; {tickerSymbol =&gt; 'IBM'} });
     = $call-&gt;({ count =&gt; 5, request =&gt; {tickerSymbol =&gt; 'IBM'} }
        , 'UTF-8');
</pre>
<p>If the first arguments for the code ref is a HASH, then there may be a second which specifies the required character-set. The default is &quot;UTF-8&quot;, which is very much advised.</p>
<p><i>Parameter unpacking (Document Style)</i></p>
<p>In the example situation of previous section, you may simplify the call even further. To understand how, we need to understand the parameter unpacking algorithm.</p>
<p>The structure which we need to end up with, looks like this</p>

<pre>  $call-&gt;(\%data, $charset);
  %data = ( Header =&gt; {count =&gt; 5}
          , Body   =&gt;
             { request =&gt; {tickerSymbol =&gt; 'IBM'} }
          );
</pre>
<p>The structure of the SOAP message is directly mapped on this nested complex HASH. But is inconvenient to write each call like this, therefore the $call parameters are transformed into the required structure according to the following rules:</p>
<dl> 
<dt>1.</dt> 
<dd>if called with a LIST, then that will become a HASH</dd> 
<dt>2.</dt> 
<dd>when a &quot;Header&quot; and/or &quot;Body&quot; are found in the HASH, those are used</dd> 
<dt>3.</dt> 
<dd>if there are more parameters in the HASH, then those with names of known header and headerfault message parts are moved to the &quot;Header&quot; sub-structure. Body and fault message parts are moved to the &quot;Body&quot; sub-structure.</dd> 
<dt>4.</dt> 
<dd>If the &quot;Body&quot; sub-structure is empty, and there is only one body part expected, then all remaining parameters are put in a HASH for that part. This also happens if there are not parameters: it will result in an empty HASH for that block.</dd>
</dl>
<p>So, in our case this will also do, because &quot;count&quot; is a known part, and &quot;request&quot; gets all left-overs, being the only body part.</p>

<pre> my $got = $call-&gt;(count =&gt; 5, tickerSymbol =&gt; 'IBM');
</pre>
<p>This does not work if the block element is a simple type. In most existing Document style SOAP schemas, this simplification probably is possible.</p>
<p><i>Understanding the output (Document style)</i></p>
<p>The $got is a HASH, which will not be simplified automatically: it may change with future extensions of the interface. The return is a complex nested structure, and Data::Dumper is your friend.</p>

<pre> $got = { answer =&gt; { price =&gt; 16.3 } }
</pre>
<p>To access the value use</p>

<pre> printf &quot;%.2f US\$\n&quot;, $got-&gt;{answer}-&gt;{price};
 printf &quot;%.2f US\$\n&quot;, $got-&gt;{answer}{price};   # same
</pre>
<p>or</p>

<pre> my $answer = $got-&gt;{answer};
 printf &quot;%.2f US\$\n&quot;, $answer-&gt;{price};
</pre>
<p><i>Calling the server (SOAP-RPC style literal)</i></p>
<p>SOAP-RPC style messages which have &quot;&lt;use=literal&quot;&gt; cannot be used without a little help. However, one extra definition per procedure call suffices.</p>
<p>This a complete code example, although you need to fill in some specifics about your environment. If you have a WSDL file, then it will be a little simpler, see <b>XML::Compile::WSDL11::compileClient()</b>.</p>

<pre> # You probably need these
 use XML::Compile::SOAP11::Client;
 use XML::Compile::Transport::SOAPHTTP;
 use XML::Compile::Util  qw/pack_type/;
 # Literal style RPC
 my $outtype = pack_type $MYNS, 'myFunction';
 my $intype  = pack_type $MYNS, 'myFunctionResponse';
 # Encoded style RPC (see next section on these functions)
 my $outtype = \&amp;my_pack_params;
 my $intype  = \&amp;my_unpack_params;
 # For all RPC calls, you need this only once (or have a WSDL):
 my $transp  = XML::Compile::Transport::SOAPHTTP-&gt;new(...);
 my $http    = $transp-&gt;compileClient(...);
 my $soap    = XML::Compile::SOAP11::Client-&gt;new(...);
 my $send    = $soap-&gt;compileMessage('SENDER',   style =&gt; $style, ...);
 my $get     = $soap-&gt;compileMessage('RECEIVER', style =&gt; $style, ...);
 # Per RPC procedure
 my $myproc = $soap-&gt;compileClient
   ( name   =&gt; 'MyProc'
   , encode =&gt; $send, decode =&gt; $get, transport =&gt; $http
   );
 my $answer = $myproc-&gt;(@parameters);   # as document style
</pre>
<p>Actually, the @paramers are slightly less flexible as in document style SOAP. If you use header blocks, then the called CODE reference will not be able to distinguish between parameters for the RPC block and parameters for the header blocks.</p>

<pre>  my $answer = $trade_price
    -&gt;( {symbol =&gt; 'IBM'}    # the RPC package implicit
      , transaction =&gt; 5     # in the header
      );
</pre>
<p>When the number of arguments is odd, the first is indicating the RPC element, and the other pairs refer to header blocks.</p>
<p>The $answer structure may contain a &quot;Fault&quot; entry, or a decoded datastructure with the results of your query. One call using Data::Dumper will show you more than I can explain in a few hundred words.</p>
<p><i>Calling the server (SOAP-RPC style, encoded)</i></p>
<p>SOAP-RPC is a simplification of the interface description: basically, the interface is not described at all, but left to good communication between the client and server authors. In strongly typed languages, this is quite simple to enforce: the client side and server side use the same method prototypes. However, in Perl we are blessed to go without these strongly typed prototypes.</p>
<p>The approach of SOAP::Lite, is to guess the types of the passed parameters. For instance, &quot;42&quot; will get passed as Integer. This may lead to nasty problems: a float parameter &quot;2.0&quot; will get passed as integer &quot;2&quot;, or a string representing a house number &quot;8&quot; is passed as an number. This may not be accepted by the SOAP server.</p>
<p>So, using SOAP-RPC in XML::Compile::SOAP will ask a little more effort from you: you have to state parameter types explicitly. In the <i>examples/namesservice/</i> directory, you find a detailed example. You have to create a CODE ref which produces the message, using methods defined provided by XML::Compile::SOAP11::Encoding.</p>
<p><i>Faults (Document and RPC style)</i></p>
<p>Faults and headerfaults are a slightly different story: the type which is specified with them is not of the fault XML node itself, but of the &quot;detail&quot; sub-element within the standard fault structure.</p>
<p>When producing the data for faults, you must be aware of the fact that the structure is different for SOAP1.1 and SOAP1.2. When interpreting faults, the same problems are present, although the implementation tries to help you by hiding the differences.</p>
<p>Check whether SOAP1.1 or SOAP1.2 is used by looking for a &quot;faultcode&quot; (SOAP1.1) or a &quot;Code&quot; (SOAP1.2) field in the data:</p>

<pre>  if(my $fault = $got-&gt;{Fault})
  {  if($fault-&gt;{faultcode}) { ... SOAP1.1 ... }
     elsif($fault-&gt;{Code})   { ... SOAP1.2 ... }
     else { die }
  }
</pre>
<p>In either protocol case, the following will get you at a compatible structure in two steps:</p>

<pre>  if(my $fault = $got-&gt;{Fault})
  {   my $decoded = fault-&gt;{_NAME}};
      print $got-&gt;{$decoded}-&gt;{code};
      ...
  }
</pre>
<p>See the respective manuals XML::Compile::SOAP11 and XML::Compile::SOAP12 for the hairy details. But one thing can be said: when the fault is declared formally, then the &quot;_NAME&quot; will be the name of that part.</p> <h3>SOAP without WSDL (Document style)</h3>
<p>See the manual page of XML::Compile::WSDL11 to see how simple you can use this module when you have a WSDL file at hand. The creation of a correct WSDL file is NOT SIMPLE.</p>
<p>When using SOAP without WSDL file, it gets a little bit more complicate to use: you need to describe the content of the messages yourself. The following example is used as test-case &quot;t/10soap11.t&quot;, directly taken from the SOAP11 specs section 1.3 example 1.</p>

<pre> # for simplification
 my $TestNS   = 'http://test-types';
 use XML::Compile::Util qw/SCHEMA2001/;
 my $SchemaNS = SCHEMA2001;
</pre>
<p>First, the schema (hopefully someone else created for you, because they can be quite hard to create correctly) is in file &quot;myschema.xsd&quot;</p>

<pre> &lt;schema targetNamespace=&quot;$TestNS&quot;
   xmlns=&quot;$SchemaNS&quot;&gt;
 &lt;element name=&quot;GetLastTradePrice&quot;&gt;
   &lt;complexType&gt;
      &lt;all&gt;
        &lt;element name=&quot;symbol&quot; type=&quot;string&quot;/&gt;
      &lt;/all&gt;
   &lt;/complexType&gt;
 &lt;/element&gt;
 &lt;element name=&quot;GetLastTradePriceResponse&quot;&gt;
   &lt;complexType&gt;
      &lt;all&gt;
         &lt;element name=&quot;price&quot; type=&quot;float&quot;/&gt;
      &lt;/all&gt;
   &lt;/complexType&gt;
 &lt;/element&gt;
 &lt;element name=&quot;Transaction&quot; type=&quot;int&quot;/&gt;
 &lt;/schema&gt;
</pre>
<p>Ok, now the program you create the request:</p>

<pre> use XML::Compile::SOAP11;
 use XML::Compile::Util  qw/pack_type/;
 my $soap   = XML::Compile::SOAP11-&gt;new;
 $soap-&gt;schemas-&gt;importDefinitions('myschema.xsd');
 my $get_price = $soap-&gt;compileMessage
   ( 'SENDER'
   , header =&gt;
      [ transaction =&gt; pack_type($TestNS, 'Transaction') ]
   , body  =&gt;
      [ request =&gt; pack_type($TestNS, 'GetLastTradePrice') ]
   , mustUnderstand =&gt; 'transaction'
   , destination    =&gt; [ transaction =&gt; 'NEXT http://actor' ]
   );
</pre>
<p>&quot;INPUT&quot; is used in the WSDL terminology, indicating this message is an input message for the server. This $get_price is a WRITER. Above is done only once in the initialization phase of your program.</p>
<p>At run-time, you have to call the CODE reference with a data-structure which is compatible with the schema structure. (See <b>XML::Compile::Schema::template()</b> if you have no clue how it should look) So: let's send this:</p>

<pre> # insert your data
 my %data_in = (transaction =&gt; 5, request =&gt; {symbol =&gt; 'DIS'});
 my %data_in = (transaction =&gt; 5, symbol =&gt; 'DIS'); # alternative
 # create a XML::LibXML tree
 my $xml  = $get_price-&gt;(\%data_in, 'UTF-8');
 print $xml-&gt;toString;
</pre>
<p>And the output is:</p>

<pre> &lt;SOAP-ENV:Envelope
    xmlns:x0=&quot;http://test-types&quot;
    xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;&gt;
   &lt;SOAP-ENV:Header&gt;
     &lt;x0:Transaction
       mustUnderstand=&quot;1&quot;
       actor=&quot;http://schemas.xmlsoap.org/soap/actor/next http://actor&quot;&gt;
         5
     &lt;/x0:Transaction&gt;
   &lt;/SOAP-ENV:Header&gt;
   &lt;SOAP-ENV:Body&gt;
     &lt;x0:GetLastTradePrice&gt;
       &lt;symbol&gt;DIS&lt;/symbol&gt;
     &lt;/x0:GetLastTradePrice&gt;
   &lt;/SOAP-ENV:Body&gt;
 &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>Some transport protocol will sent this data from the client to the server. See XML::Compile::Transport::SOAPHTTP, as one example.</p>
<p>On the SOAP server side, we will parse the message. The string $soap contains the XML. The program looks like this:</p>

<pre> my $server = $soap-&gt;compileMessage # create once
  ( 'RECEIVER'
  , header =&gt; [ transaction =&gt; pack_type($TestNS, 'Transaction') ]
  , body   =&gt; [ request =&gt; pack_type($TestNS, 'GetLastTradePrice') ]
  );
 my $data_out = $server-&gt;($soap);   # call often
</pre>
<p>Now, the $data_out reference on the server, is stucturally exactly equivalent to the %data_in from the client.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
