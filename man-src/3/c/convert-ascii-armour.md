---
title: "Convert::ASCII::Armour(3)"
name: "convert-ascii-armour"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-ascii-armour/"
description: "Convert::ASCII::Armour – Convert binary octets into ASCII armoured messages."
---

<p>Convert::ASCII::Armour – Convert binary octets into ASCII armoured messages.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $converter = new Convert::ASCII::Armour; 
    my $message   = $converter-&gt;armour( 
                        Object   =&gt; "FOO RECORD", 
                        Headers  =&gt; { 
                                      Table   =&gt; "FooBar", 
                                      Version =&gt; "1.23", 
                                    },
                        Content  =&gt; { 
                                      Key  =&gt; "0x8738FA7382", 
                                      Name =&gt; "Zoya Hall",
                                      Pic  =&gt; "....",  # gif 
                                    },
                        Compress =&gt; 1,
                    );
    print $message; 
    -----BEGIN COMPRESSED FOO RECORD-----
    Version: 1.23
    Table: FooBar
    eJwzZzA0Z/BNLS5OTE8NycgsVgCiRIVciIAJg6EJg0tiSaqhsYJvYlFy...
    XnpOZl5qYlJySmpaekZmVnZObl5+QWFRcUlpWXlFZRWXAk7g6OTs4urm...
    Fh4VGaWAR5ehkbGJqZm5hSUeNXWKDsoGcWpaGpq68bba0dWxtTVmDOYM...
    NzuZ
    =MxpZvjkrv5XyhkVCuXmsBQ==
    -----END COMPRESSED FOO RECORD-----
    my $decoded   = $converter-&gt;unarmour( $message ) 
                     || die $converter-&gt;errstr();</code></pre><h2>DESCRIPTION</h2>
<p>This module converts hashes of binary octets into ASCII messages suitable for transfer over 6-bit clean transport channels. The encoded ASCII resembles PGP's armoured messages, but are in no way compatible with PGP.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor.</p> <h3><b>armour()</b></h3>
<p>Converts a hash of binary octets into an ASCII encoded message. The encoded message has 4 parts: head and tail strings that act as identifiers and delimiters, a cluster of headers at top of the message, Base64 encoded message body and a Base64 encoded MD5 digest of the message body. <b>armour()</b> takes a hash as argument with following keys:</p>
<dl> 
<dt><b>Object</b></dt> 
<dd>An identification string embedded in head and tail strings.</dd> 
<dt><b>Content</b></dt> 
<dd>Content is a hashref that contains the binary octets to be encoded. This hash is serialized, compressed (if specified) and encoded into ASCII with MIME::Base64. The result is the body of the encoded message.</dd> 
<dt><b>Headers</b></dt> 
<dd>Headers is a hashref that contains ASCII headers that are placed at top of the encoded message. Headers are encoded as RFC822 headers.</dd> 
<dt><b>Compress</b></dt> 
<dd>A boolean parameter that forces <b>armour()</b> to compress the message body.</dd>
</dl> <h3><b>unarmour()</b></h3>
<p>Decodes an armoured ASCII message into the hash provided as argument to <b>armour()</b>. The hash contains Content, Object, and Headers. <b>unarmour()</b> performs several consistency checks and returns a non-true value on failure.</p> <h3><b>errstr()</b></h3>
<p>Returns the error message set by <b>unarmour()</b> on failure.</p> <h2>AUTHOR</h2>
<p>Vipul Ved Prakash, &lt;mail@vipul.net&gt;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2001, Vipul Ved Prakash. All rights reserved. This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>MIME::Base64</b>(3), <b>Compress::Zlib</b>(3), <b>Digest::MD5</b>(3)</p>
