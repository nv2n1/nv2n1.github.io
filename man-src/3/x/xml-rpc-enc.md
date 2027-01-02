---
title: "XML::RPC::Enc(3)"
name: "xml-rpc-enc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-enc/"
description: "XML::RPC::Enc – Base class for XML::RPC encoders"
---

<p>XML::RPC::Enc – Base class for XML::RPC encoders</p> <h2>SYNOPSIS</h2>
<p>Generic usage</p><pre><code>    use XML::RPC::Fast;
    
    my $server = XML::RPC::Fast-&gt;new( undef, encoder =&gt; XML::RPC::Enc::LibXML-&gt;new );
    my $client = XML::RPC::Fast-&gt;new( $uri, encoder =&gt; XML::RPC::Enc::LibXML-&gt;new );</code></pre><h2>METHODS</h2>
<p>The following methods should be implemented</p> <h3>new (%args)</h3>
<p>Should support arguments:</p>
<dl> 
<dt>internal_encoding [ = undef ]</dt> 
<dd>Internal encoding. &quot;undef&quot; means wide perl characters (perl-5.8.1+)</dd> 
<dt>external_encoding [ = utf-8 ]</dt> 
<dd>External encoding. Which encoding to use in composed XML</dd>
</dl> <h3>request ($method, @args) : xml byte-stream, [ new call url ]</h3>
<p>Encode request into XML</p> <h3>response (@args) : xml byte-stream</h3>
<p>Encode response into XML</p> <h3>fault ($faultcode, $faultstring) : xml byte-stream</h3>
<p>Encode fault into XML</p> <h3>registerClass ($class_name,$encoder_cb)</h3>
<p>Register encoders for custom Perl types</p>
<p>Encoders description:</p>

<pre>    # Generic:
    $simple_encoder_cb = sub {
        my $object = shift;
        # ...
        return type =&gt; $string;
    };
    # Encoder-dependent (XML::RPC::Enc::LibXML)
    $complex_encoder_cb = sub {
        my $object = shift;
        # ...
        return XML::LibXML::Node;
    };
</pre>
<p>Samples:</p>

<pre>    $enc-&gt;registerClass( DateTime =&gt; sub {
        return ( 'dateTime.iso8601' =&gt; $_[0]-&gt;strftime('%Y%m%dT%H%M%S.%3N%z') );
    });
    # Encoder-dependent (XML::RPC::Enc::LibXML)
    $enc-&gt;registerClass( DateTime =&gt; sub {
        my $node = XML::LibXML::Element-&gt;new('dateTime.iso8601');
        $node-&gt;appendText($_[0]-&gt;strftime('%Y%m%dT%H%M%S.%3N%z'));
        return $node;
    });
</pre> <h3>decode ($xml) : $methodname, @args</h3>
<p>Decode request xml</p> <h3>decode ($xml) : @args</h3>
<p>Decode response xml</p> <h3>decode ($xml) : { fault =&gt; { faultCode =&gt; ..., faultString =&gt; ... } }</h3>
<p>Decode fault xml</p> <h3>registerType ($xmlrpc_type,$decoder_cb)</h3>
<p>Register decoders for XML-RPC types</p>
<p>$decoder_cb is depends on encoder implementation.</p>
<p>Samples for XML::RPC::Enc::LibXML</p>

<pre>    $enc-&gt;registerType( base64 =&gt; sub {
        my $node = shift;
        return MIME::Base64::decode($node-&gt;textContent);
    });
    $enc-&gt;registerType( 'dateTime.iso8601' =&gt; sub {
        my $node = shift;
        return DateTime::Format::ISO8601-&gt;parse_datetime($node-&gt;textContent);
    });
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008-2009 Mons Anderson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons@cpan.org&gt;&quot;</p>
