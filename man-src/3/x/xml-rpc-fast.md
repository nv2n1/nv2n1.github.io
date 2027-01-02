---
title: "XML::RPC::Fast(3)"
name: "xml-rpc-fast"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-fast/"
description: "XML::RPC::Fast – Fast and modular implementation for an XML-RPC client and server"
---

<p>XML::RPC::Fast – Fast and modular implementation for an XML-RPC client and server</p> <h2>SYNOPSIS</h2>
<p>Generic usage</p><pre><code>    use XML::RPC::Fast;
    
    my $server = XML::RPC::Fast-&gt;new( undef, %args );
    my $client = XML::RPC::Fast-&gt;new( $uri,  %args );</code></pre><p>Create a simple XML-RPC service:</p><pre><code>    use XML::RPC::Fast;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        undef,                         # the url is not required by server
        external_encoding =&gt; 'koi8-r', # any encoding, accepted by Encode
        #internal_encoding =&gt; 'koi8-r', # not supported for now
    );
    my $xml = do { local $/; &lt;STDIN&gt; };
    length($xml) == $ENV{CONTENT_LENGTH} or warn "Content-Length differs from actually received";
    
    print "Content-type: text/xml; charset=$rpc-&gt;{external_encoding}\n\n";
    print $rpc-&gt;receive( $xml, sub {
        my ( $methodname, @params ) = @_;
        return { you_called =&gt; $methodname, with_params =&gt; \@params };
    } );</code></pre><p>Make a call to an XML-RPC service:</p><pre><code>    use XML::RPC::Fast;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        'http://your.hostname/rpc/url'
    );
    
    # Syncronous call
    my @result = $rpc-&gt;req(
        call =&gt; [ 'examples.getStateStruct', { state1 =&gt; 12, state2 =&gt; 28 } ],
        url =&gt; 'http://...',
    );
    
    # Syncronous call (compatibility method)
    my @result = $rpc-&gt;call( 'examples.getStateStruct', { state1 =&gt; 12, state2 =&gt; 28 } );
    
    # Syncronous or asyncronous call
    $rpc-&gt;req(
        call =&gt; ['examples.getStateStruct', { state1 =&gt; 12, state2 =&gt; 28 }],
        cb   =&gt; sub {
            my @result = @_;
        },
    );
    
    # Syncronous or asyncronous call (compatibility method)
    $rpc-&gt;call( sub {
        my @result = @_;
        
    }, 'examples.getStateStruct', { state1 =&gt; 12, state2 =&gt; 28 } );</code></pre><h2>DESCRIPTION</h2>
<p>XML::RPC::Fast is format-compatible with XML::RPC, but may use different encoders to parse/compose xml. Curerntly included encoder uses XML::LibXML, and is 3 times faster than XML::RPC and 75% faster, than XML::Parser implementation</p> <h2>METHODS</h2> <h3>new ($url, %args)</h3>
<p>Create XML::RPC::Fast object, server if url is undef, client if url is defined</p> <h3>req( %ARGS )</h3>
<p>Clientside. Make syncronous or asyncronous call (depends on UA).</p>
<p>If have cb, will invoke $cb with results and should not croak</p>
<p>If have no cb, will return results and croak on error (only syncronous UA)</p>
<p>Arguments are</p>
<dl> 
<dt>call =&gt; [ methodName =&gt; @args ]</dt> 
<dd>array ref of call arguments. Required</dd> 
<dt>cb =&gt; $cb-&gt;(@results)</dt> 
<dd>Invocation callback. Optional for syncronous UA. Behaviour is same as in call with $cb and without</dd> 
<dt>url =&gt; $request_url</dt> 
<dd>Alternative invocation URL. Optional. By default will be used defined from constructor</dd> 
<dt>headers =&gt; { http-headers hashref }</dt> 
<dd>Additional http headers to request</dd> 
<dt>external_encoding =&gt; '...,</dt> 
<dd>Specify the encoding, used inside XML container just for this request. Passed to encoder</dd>
</dl> <h3>call( 'method_name', @arguments ) : @results</h3>
<p>Clientside. Make syncronous call and return results. Croaks on error. Just a simple wrapper around &quot;req&quot;</p> <h3>call( $cb-&gt;(@res), 'method_name', @arguments ): void</h3>
<p>Clientside. Make syncronous or asyncronous call (depends on UA) and invoke $cb with results. Should not croak. Just a simple wrapper around &quot;req&quot;</p> <h3>receive ( $xml, $handler-&gt;($methodName,@args) ) : xml byte-stream</h3>
<p>Serverside. Process received XML and invoke $handler with parameters $methodName and @args and returns response XML</p>
<p>On error conditions $handler could set $XML::RPC::Fast::faultCode and die, or return &quot;rpcfault($faultCode,$faultString)&quot;</p>

<pre>    -&gt;receive( $xml, sub {
        # ...
        return rpcfault( 3, &quot;Some error&quot; ) if $error_condition
        $XML::RPC::Fast::faultCode = 4 and die &quot;Another error&quot; if $another_error_condition;
        return { call =&gt; $methodname, params =&gt; \@params };
    })
</pre> <h3>registerType</h3>
<p>Proxy-method to encoder. See XML::RPC::Enc</p> <h3>registerClass</h3>
<p>Proxy-method to encoder. See XML::RPC::Enc</p> <h2>OPTIONS</h2>
<p>Below is the options, accepted by <b>new()</b></p> <h3>ua</h3>
<p>Client only. Useragent object, or package name</p>

<pre>    -&gt;new( $url, ua =&gt; 'LWP' ) # same as XML::RPC::UA::LWP
    # or 
    -&gt;new( $url, ua =&gt; 'XML::RPC::UA::LWP' )
    # or 
    -&gt;new( $url, ua =&gt; XML::RPC::UA::LWP-&gt;new( ... ) )
    # or 
    -&gt;new( $url, ua =&gt; XML::RPC::UA::Curl-&gt;new( ... ) )
</pre> <h3>timeout</h3>
<p>Client only. Timeout for calls. Passed directly to UA</p>

<pre>    -&gt;new( $url, ua =&gt; 'LWP', timeout =&gt; 10 )
</pre> <h3>useragent</h3>
<p>Client only. Useragent string. Passed directly to UA</p>

<pre>    -&gt;new( $url, ua =&gt; 'LWP', useragent =&gt; 'YourClient/1.11' )
</pre> <h3>encoder</h3>
<p>Client and server. Encoder object or package name</p>

<pre>    -&gt;new( $url, encoder =&gt; 'LibXML' )
    # or 
    -&gt;new( $url, encoder =&gt; 'XML::RPC::Enc::LibXML' )
    # or 
    -&gt;new( $url, encoder =&gt; XML::RPC::Enc::LibXML-&gt;new( ... ) )
</pre> <h3>internal_encoding <b>NOT IMPLEMENTED YET</b></h3>
<p>Specify the encoding you are using in your code. By default option is undef, which means flagged utf-8 For translations is used Encode, so the list of accepted encodings fully derived from it.</p> <h3>external_encoding</h3>
<p>Specify the encoding, used inside XML container. By default it's utf-8. Passed directly to encoder</p>

<pre>    -&gt;new( $url, encoder =&gt; 'LibXML', external_encoding =&gt; 'koi8-r' )
</pre> <h2>ACCESSORS</h2> <h3>url</h3>
<p>Get or set client url</p> <h3>encoder</h3>
<p>Direct access to encoder object</p> <h3>ua</h3>
<p>Direct access to useragent object</p> <h2>FUNCTIONS</h2> <h3>rpcfault(faultCode, faultString)</h3>
<p>Returns hash structure, that may be returned by serverside handler, instead of die. Not exported by default</p> <h2>CUSTOM TYPES</h2> <h3>sub {{ 'base64' =&gt; encode_base64($data) }}</h3>
<p>When passing a CODEREF as a value, encoder will simply use the returned hashref as a type =&gt; value pair.</p> <h3>bless( do{\(my $o = encode_base64('test') )}, 'base64' )</h3>
<p>When passing SCALARREF as a value, package name will be taken as type and dereference as a value</p> <h3>bless( do{\(my $o = { something =&gt;'complex' } )}, 'base64' )</h3>
<p>When passing REFREF as a value, package name will be taken as type and XML::Hash::LX&quot;::hash2xml(deref)&quot; would be used as value</p> <h3>customtype( $type, $data )</h3>
<p>Easily compose SCALARREF based custom type</p> <h2>BUGS &amp; SUPPORT</h2>
<p>Bugs reports and testcases are welcome.</p>
<p>It you write your own Enc or UA, I may include it into distribution</p>
<p>If you have propositions for default custom types (see Enc), send me patches</p>
<p>See &lt;http://rt.cpan.org&gt; to report and view bugs.</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008-2009 Mons Anderson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
