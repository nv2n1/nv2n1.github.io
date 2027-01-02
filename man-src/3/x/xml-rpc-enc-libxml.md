---
title: "XML::RPC::Enc::LibXML(3)"
name: "xml-rpc-enc-libxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-enc-libxml/"
description: "XML::RPC::Enc::LibXML – Encode/decode XML-RPC using LibXML"
---

<p>XML::RPC::Enc::LibXML – Encode/decode XML-RPC using LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::RPC::Fast;
    use XML::RPC::Enc::LibXML;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        $uri,
        encoder =&gt; XML::RPC::Enc::LibXML-&gt;new(
            # internal_encoding currently not implemented, always want wide chars
            internal_encoding =&gt; undef,
            external_encoding =&gt; 'windows-1251',
        )
    );
    $rpc-&gt;registerType( base64 =&gt; sub {
        my $node = shift;
        return MIME::Base64::decode($node-&gt;textContent);
    });
    $rpc-&gt;registerType( 'dateTime.iso8601' =&gt; sub {
        my $node = shift;
        return DateTime::Format::ISO8601-&gt;parse_datetime($node-&gt;textContent);
    });
    $rpc-&gt;registerClass( DateTime =&gt; sub {
        return ( 'dateTime.iso8601' =&gt; $_[0]-&gt;strftime('%Y%m%dT%H%M%S.%3N%z') );
    });
    $rpc-&gt;registerClass( DateTime =&gt; sub {
        my $node = XML::LibXML::Element-&gt;new('dateTime.iso8601');
        $node-&gt;appendText($_[0]-&gt;strftime('%Y%m%dT%H%M%S.%3N%z'));
        return $node;
    });</code></pre><h2>DESCRIPTION</h2>
<p>Default encoder/decoder for XML::RPC::Fast</p>
<p>If MIME::Base64 is installed, decoder for &quot;XML-RPC&quot; type &quot;base64&quot; will be setup</p>
<p>If DateTime::Format::ISO8601 is installed, decoder for &quot;XML-RPC&quot; type &quot;dateTime.iso8601&quot; will be setup</p>
<p>Also will be setup by default encoders for Class::Date and DateTime (will be encoded as &quot;dateTime.iso8601&quot;)</p>
<p>Ty avoid default decoders setup:</p>

<pre>    BEGIN {
        $XML::RPC::Enc::LibXML::TYPES{base64} = 0;
        $XML::RPC::Enc::LibXML::TYPES{'dateTime.iso8601'} = 0;
    }
    use XML::RPC::Enc::LibXML;
</pre> <h2>IMPLEMENTED METHODS</h2> <h3>new</h3> <h3>request</h3> <h3>response</h3> <h3>fault</h3> <h3>decode</h3> <h3>registerType</h3> <h3>registerClass</h3> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>XML::RPC::Enc <p>Base class (also contains documentation)</p> </dd>
</dl>
<p>Q: What is the legal syntax (and range) for integers? <br/> How to deal with leading zeros? <br/> Is a leading plus sign allowed? <br/> How to deal with whitespace?</p>
<p>A: An integer is a 32-bit signed number. <br/> You can include a plus or minus at the beginning of a string of numeric characters. <br/> Leading zeros are collapsed. <br/> Whitespace is not permitted. <br/> Just numeric characters preceded by a plus or minus.</p>
<p>Q: What is the legal syntax (and range) for floating point values (doubles)? <br/> How is the exponent represented? <br/> How to deal with whitespace? <br/> Can infinity and &quot;not a number&quot; be represented?</p>
<p>A: There is no representation for infinity or negative infinity or &quot;not a number&quot;. <br/> At this time, only decimal point notation is allowed, a plus or a minus, <br/> followed by any number of numeric characters, <br/> followed by a period and any number of numeric characters. <br/> Whitespace is not allowed. <br/> The range of allowable values is implementation-dependent, is not specified.</p>

<pre>                # int
                '+0' =&gt; 0
                '-0' =&gt; 0
                '+1234567' =&gt; 1234567
                '0777' =&gt; 777
                '0000000000000' =&gt; 0
                '0000000000000000000000000000000000000000000000000' =&gt; 0
                # not int
                '999999999999999999999999999999999999';
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008-2009 Mons Anderson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons@cpan.org&gt;&quot;</p>
