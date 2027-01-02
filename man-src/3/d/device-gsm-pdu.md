---
title: "Device::Gsm::Pdu(3)"
name: "device-gsm-pdu"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-gsm-pdu/"
description: "Device::Gsm::Pdu – library to manage PDU encoded data for GSM messaging"
---

<p>Device::Gsm::Pdu – library to manage PDU encoded data for GSM messaging</p> <h2>WARNING</h2>
<pre>   This is C&lt;BETA&gt; software, still needs extensive testing and
   support for custom GSM commands, so use it at your own risk,
   and without C&lt;ANY&gt; warranty! Have fun.
</pre> <h2>NOTICE</h2>
<pre>    This module is meant to be used internally by C&lt;Device::Gsm&gt; class,
    so you probably do not want to use it directly.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Gsm::Pdu;
  # DA is destination address
  $DA = Device::Gsm::Pdu::encode_address('+39347101010');
  $number = Device::Gsm::Pdu::decode_address( $DA );
  # Encode 7 bit text to send messages
  $text = Device::Gsm::Pdu::encode_text7('hello');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Device::Gsm::Pdu&quot; module includes a few basic functions to deal with SMS in PDU mode, such as encoding GSM addresses (phone numbers) and, for now only, 7 bit text.</p> <h2>FUNCTIONS</h2> <h3>decode_address( pdu_encoded_address )</h3>
<p>Takes a PDU encoded address and decodes into human-readable mobile number. If number type is international, result will be prepended with a `+' sign.</p>
<p>Clearly, it is intended as an internal function.</p>
<p><i>Example</i></p>

<pre>    print Device::Gsm::Pdu::decode_address( '0B919343171010F0' );
    # prints `+39347101010';
</pre> <h3>encode_address( mobile_number )</h3>
<p>Takes a mobile number and encodes it as DA (destination address). If it begins with a `+', as in `+39328101010', it is treated as an international number.</p>
<p><i>Example</i></p>

<pre>    print Device::Gsm::Pdu::encode_address( '+39347101010' );
    # prints `0B919343171010F0'
</pre> <h3>encode_text7( text_string )</h3>
<p>Encodes some text ASCII string in 7 bits PDU format, including a header byte which tells the length is septets. This is the only 100% supported mode to encode text.</p>
<p><i>Example</i></p>

<pre>    print Device::Gsm::Pdu::encode_text7( 'hellohello' );
    # prints `0AE832...'
</pre> <h3>pdu_to_latin1($pdu)</h3>
<p>Converts a PDU (without the initial length octet) into a latin1 string.</p>
<p><i>Example</i></p>

<pre>    my $pdu = 'CAFA9C0E0ABBDF7474590E8296E56C103A3C5E97E5';
    print Device::Gsm::Pdu::pdu_to_latin1($pdu);
    # prints `Just another Perl hacker'
</pre> <h3>latin1_to_pdu($text)</h3>
<p>Converts a text string in latin1 encoding (ISO-8859-1) into a PDU string.</p>
<p><i>Example</i></p>

<pre>    my $text = &quot;Just another Perl hacker&quot;;
    print Device::Gsm::Pdu::latin1_to_pdu($text);
    # prints `CAFA9C0E0ABBDF7474590E8296E56C103A3C5E97E5'
</pre> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it only under the terms of Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Device::Gsm</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
