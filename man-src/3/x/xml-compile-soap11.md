---
title: "XML::Compile::SOAP11(3)"
name: "xml-compile-soap11"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap11/"
description: "XML::Compile::SOAP11 – SOAP 1.1 protocol"
---

<p>XML::Compile::SOAP11 – SOAP 1.1 protocol</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP11 has extra code in
   XML::Compile::SOAP11::Encoding
 XML::Compile::SOAP11
   is a XML::Compile::SOAP
 XML::Compile::SOAP11 is extended by
   XML::Compile::SOAP11::Client
   XML::Compile::SOAP11::Server
</pre> <h2>SYNOPSIS</h2>
<pre><code> # use either XML::Compile::SOAP11::Client or ::Server
 # See XML::Compile::SOAP for global usage examples.</code></pre><h2>DESCRIPTION</h2>
<p>This module handles the SOAP protocol version 1.1. See <i>http://www.w3.org/TR/2000/NOTE-SOAP-20000508/</i>). The implementation tries to behave like described in <i>http://www.ws-i.org/Profiles/BasicProfile-1.0.html</i></p>
<p>Two extensions are made: the SOAP11 client XML::Compile::SOAP11::Client. and server in XML::Compile::SOAP11::Server.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::SOAP.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::SOAP.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile::SOAP.</p>
<dl> 
<dt>$obj-&gt;<b>new</b>(%options)</dt> 
<dd>To simplify the URIs of the actors, as specified with the &quot;destination&quot; option, you may use the STRING &quot;NEXT&quot;. It will be replaced by the right URI.  <pre> -Option    --Defined in        --Default
  media_type  XML::Compile::SOAP  text/xml
  schemas     XML::Compile::SOAP  created internally
    </pre> </dd>
</dl> <dl> 
<dt>media_type =&gt; MIMETYPE</dt> 
 
<dt>schemas =&gt; &quot;XML::Compile::Cache&quot; object</dt> 

</dl> 
<dl> 
<dt>XML::Compile::SOAP11-&gt;<b>register</b>($uri, $envns)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in XML::Compile::SOAP</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in XML::Compile::SOAP.</p>
<dl> 
<dt>$obj-&gt;<b>mediaType</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP</dd> 
<dt>$obj-&gt;<b>schemas</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP</dd>
</dl> <h3>Single message</h3>
<p>Extends &quot;Single message&quot; in XML::Compile::SOAP.</p>
<dl> 
<dt>$obj-&gt;<b>compileMessage</b>( &lt;'SENDER'|'RECEIVER'&gt;, %options )</dt> 
<dd> <pre> -Option        --Defined in        --Default
  body            XML::Compile::SOAP  []
  destination     XML::Compile::SOAP  []
  faults          XML::Compile::SOAP  []
  header          XML::Compile::SOAP  undef
  headerfault                         []
  mustUnderstand  XML::Compile::SOAP  []
  procedure       XML::Compile::SOAP  undef
  role            XML::Compile::SOAP  ULTIMATE
  roles           XML::Compile::SOAP  []
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; ENTRIES|HASH</dt> 
 
<dt>destination =&gt; ARRAY-OF-PAIRS</dt> 
 
<dt>faults =&gt; ENTRIES|HASH</dt> 
 
<dt>header =&gt; ENTRIES|HASH</dt> 
 
<dt>headerfault =&gt; ENTRIES</dt> 
<dd>ARRAY of simple name with element references, for all expected faults. There can be unexpected faults, which will not get decoded automatically.</dd> 
<dt>mustUnderstand =&gt; STRING|ARRAY-OF-STRING</dt> 
 
<dt>procedure =&gt; TYPE</dt> 
 
<dt>role =&gt; URI|ARRAY-OF-URI</dt> 
 
<dt>roles =&gt; ARRAY-OF-URI</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>messageStructure</b>($xml)</dt> 
 
<dt>XML::Compile::SOAP11-&gt;<b>messageStructure</b>($xml)</dt> 
<dd>Inherited, see &quot;Single message&quot; in XML::Compile::SOAP</dd>
</dl> <h3>Helpers</h3>
<p>Extends &quot;Helpers&quot; in XML::Compile::SOAP.</p> <h3>Transcoding</h3>
<p>Extends &quot;Transcoding&quot; in XML::Compile::SOAP.</p>
<dl> 
<dt>$obj-&gt;<b>replyMustUnderstandFault</b>($type)</dt> 
<dd>Inherited, see &quot;Transcoding&quot; in XML::Compile::SOAP</dd> 
<dt>$obj-&gt;<b>roleAbbreviation</b>($uri)</dt> 
<dd>Inherited, see &quot;Transcoding&quot; in XML::Compile::SOAP</dd> 
<dt>$obj-&gt;<b>roleURI</b>($uri|STRING)</dt> 
<dd>Inherited, see &quot;Transcoding&quot; in XML::Compile::SOAP</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::SOAP.</p> <h3>SOAP introduction</h3>
<p>Extends &quot;SOAP introduction&quot; in XML::Compile::SOAP.</p> <h3>Supported servers</h3>
<p>Extends &quot;Supported servers&quot; in XML::Compile::SOAP.</p> <h3>Naming types and elements</h3>
<p>Extends &quot;Naming types and elements&quot; in XML::Compile::SOAP.</p> <h3>Client and Server implementations</h3>
<p>Extends &quot;Client and Server implementations&quot; in XML::Compile::SOAP.</p> <h3>Use of wildcards (any and anyAttribute)</h3>
<p>Extends &quot;Use of wildcards (any and anyAttribute)&quot; in XML::Compile::SOAP.</p> <h3>Header and Body entries</h3>
<p>You only call <b>compileMessage()</b> explicitly if you do not have a WSDL file which contains this information. In the unlucky situation, you have to dig out the defined types by hand.</p>
<p>But even with a WSDL, there are still a few problems you may encounter. For instance, the WSDL will not contain &quot;mustUnderstand&quot; and &quot;actor&quot; header routing information. You can add these to the compileClient call</p>

<pre>  my $call = $wsdl-&gt;compileClient
    ( 'MyCall'
    , mustUnderstand =&gt; 'h1'
    , destination    =&gt; [ h1 =&gt; 'NEXT' ]
    );
</pre>
<p><i>Simplest form</i></p>
<p>In the simplest form, the &quot;header&quot; and &quot;body&quot; refer (optionally) to a list of PAIRS, each containing a free to choose unique label and the type of the element. The unique label will be used in the Perl HASH which represents the message.</p>

<pre> my $h1el = pack_type $myns, $some_local;
 my $b1el = 'myprefix:$other_local';
 my $encode_query = $client-&gt;compileMessage
   ( 'SENDER'
   , header   =&gt; [ h1 =&gt; $h1el ]
   , body     =&gt; [ b1 =&gt; $b1el ]
   , mustUnderstand =&gt; 'h1'
   , destination    =&gt; [ h1 =&gt; 'NEXT' ]
   );
</pre>
<p><i>Most powerful form</i></p>
<p>When the simple form is too simple, you can use a HASH for the header, body or both. The HASH structure is much like the WSDL structure. For example:</p>

<pre> my $encode_query = $client-&gt;compileMessage
   ( 'SENDER'
   , header   =&gt;
      { use   =&gt; 'literal'
      , parts =&gt; [ { name =&gt; 'h1', element =&gt; $h1el
                   , mustUnderstand =&gt; 1, destination =&gt; 'NEXT'
                   } ]
      }
   , body     =&gt; [ b1 =&gt; $b1el ]
   );
</pre>
<p>So, the header now is one HASH, which tells us that we have a literal definition (this is the default). The optional parts for the header is an ARRAY of HASHes, each describing one part. As you can see, the mustUnderstand and destination fields are more convenient (although the other syntax will work as well).</p>
<p>If you feel the need to control the compilation of the various parts, with hooks or options (see <b>XML::Compile::Schema::compile()</b>), then have a look at <b>XML::Compile::Cache::declare()</b>. Declare how to handle the various types before you call <b>compileMessage()</b>.</p> <h3>Receiving faults in SOAP1.1</h3>
<p>When faults are received, they will be returned with the &quot;Fault&quot; key in the data structure. So:</p>

<pre>  my $answer = $call-&gt;($question);
  if($answer-&gt;{Fault}) { ... }
</pre>
<p>As extra service, for each of the fault types, as defined with compileMessage(faults), a decoded structure is included. The name of that structure can be found like this:</p>

<pre>  if(my $faults = $answer-&gt;{Fault})
  {   my $name    = $faults-&gt;{_NAME};
      my $decoded = $answer-&gt;{$name};
      ...
  }
</pre>
<p>The untranslated $faults HASH looks like this:</p>

<pre> Fault =&gt;
   { faultcode =&gt; '{http://schemas.xmlsoap.org/soap/envelope/}Server.first'
   , faultstring =&gt; 'my mistake'
   , faultactor =&gt; 'http://schemas.xmlsoap.org/soap/actor/next'
   , detail =&gt; { '{http://test-types}fault_one' =&gt; [ XMLNODES ] }
   , _NAME =&gt; 'fault1'
   }
</pre>
<p>The &quot;_NAME&quot; originates from the compileMessage(faults) option:</p>

<pre>   $soap-&gt;compileMessage('RECEIVER', ...
     , faults =&gt; [ fault1 =&gt; '{http://test-types}fault_one' ] );
</pre>
<p>Now, automatically the answer will contain the decoded fault structure as well:</p>

<pre>  fault1 =&gt;
    { code =&gt; '{http://schemas.xmlsoap.org/soap/envelope/}Server.first'
    , class  =&gt; [ 'http://schemas.xmlsoap.org/soap/envelope/'
         , 'Receiver', 'first' ]
    , reason =&gt; 'my mistake',
    , role   =&gt; 'NEXT'
    , detail =&gt; { help =&gt; 'please ignore' }
    }
</pre>
<p>The &quot;detail&quot; is the decoding of the XMLNODES, which are defined to be of type &quot;{http://test-types}fault_one&quot;.</p>
<p>The &quot;class&quot; is an unpacked version of the code. SOAP1.2 is using the (better) terms &quot;Sender&quot; and &quot;Receiver&quot;.</p>
<p>&quot;role&quot; is constructed by decoding the &quot;faultactor&quot; using <b>roleAbbreviation()</b>. The names are closer to the SOAP1.2 specification.</p>
<p>If the received fault is of an unpredicted type, then the client tries to DWIM. in the worst case, &quot;detail&quot; will list the unparsed XMLNODEs. When the XML::Compile::SOAP::Daemon server has produced the error, the content of the reply will typically be</p>

<pre> { Fault =&gt;        # SOAP version specific
    { _NAME =&gt; 'error'
    , #...more...
    }
 , error =&gt;        # less SOAP version specific, readable
    { role    =&gt; 'NEXT'
    , reason  =&gt; 'procedure xyz for SOAP11 produced an invalid response'
    , error   =&gt; 'some explanation'
    , code    =&gt;
        '{http://schemas.xmlsoap.org/soap/envelope/}Server.invalidResponse'
    , class   =&gt; [ SOAP11ENV, 'Receiver', 'invalidResponse' ],
    }
  }
</pre>
<p>Hence, a typical client routine could contain</p>

<pre>  my ($answer, $trace) = $call-&gt;(message =&gt; $message);
  if(my $f = $answer-&gt;{Fault})
  {   if($f-&gt;{_NAME} eq 'error')
      {   # server implementation error
          die &quot;SERVER ERROR:\n$answer-&gt;{error}{error}\n&quot;;
      }
      else
      {   # the fault is described in the WSDL, handle it!
          warn &quot;FAULT:\n&quot;,Dumper $answer-&gt;{$f-&gt;{_NAME}};
      }
  }
  else
  {   # correct answer
      print Dumper $answer;
  }
</pre>
<p>Or</p>

<pre>  my ($answer, $trace) = $call-&gt;(message =&gt; $message);
  $answer or die $trace-&gt;error;
</pre> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
