---
title: "Mail::Message::TransferEnc::Base64(3)"
name: "mail-message-transferenc-base64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-transferenc-base64/"
description: "Mail::Message::TransferEnc::Base64 – encode/decode base64 message bodies"
---

<p>Mail::Message::TransferEnc::Base64 – encode/decode base64 message bodies</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::TransferEnc::Base64
   is a Mail::Message::TransferEnc
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(transfer =&gt; 'base64');</code></pre><h2>DESCRIPTION</h2>
<p>Encode or decode message bodies with base64. The e-mail protocol and user agents can not handle binary data. Therefore, binary data -but even sometimes non-binary data- is encoded into ASCII, this is transportable.</p>
<p>Base64 re-groups the bits of bytes, and maps them on characters. The data contains bytes of 8 bits (an <i>octet</i>). These are repacked into groups of 6 bits, pointing in an array of characters containing “&quot;[A-Za-z0-9+/]&quot;”. This way, three data bytes become 4 base64 bytes. The encoded data will be trailed by “&quot;=&quot;” characters to align on four bytes.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::TransferEnc.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::TransferEnc.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::TransferEnc.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::TransferEnc.</p> <h3>The Encoder</h3>
<p>Extends &quot;The Encoder&quot; in Mail::Message::TransferEnc.</p>
<dl> 
<dt>$class-&gt;<b>addTransferEncoder</b>($type, $class)</dt> 
<dd>Inherited, see &quot;The Encoder&quot; in Mail::Message::TransferEnc</dd> 
<dt>$obj-&gt;<b>create</b>($type, %options)</dt> 
<dd>Inherited, see &quot;The Encoder&quot; in Mail::Message::TransferEnc</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;The Encoder&quot; in Mail::Message::TransferEnc</dd>
</dl> <h3>Encoding</h3>
<p>Extends &quot;Encoding&quot; in Mail::Message::TransferEnc.</p>
<dl> 
<dt>$obj-&gt;<b>check</b>($body, %options)</dt> 
<dd>Inherited, see &quot;Encoding&quot; in Mail::Message::TransferEnc</dd> 
<dt>$obj-&gt;<b>decode</b>($body, %options)</dt> 
<dd>Inherited, see &quot;Encoding&quot; in Mail::Message::TransferEnc  <pre> -Option     --Defined in                --Default
  result_type  Mail::Message::TransferEnc  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>encode</b>($body, %options)</dt> 
<dd>Inherited, see &quot;Encoding&quot; in Mail::Message::TransferEnc</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::TransferEnc.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::TransferEnc.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Base64 line length not padded on 4.</dt> 
<dd>While decoding base64 the data in a message body, a string was found which was not padded into a multiple of four bytes. This is illegal, and therefore this data is ignored. Cast by decode()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: decoder for transfer encoding $type does not work: $@</dt> 
<dd>Compiling the required transfer encoding resulted in errors, which means that the decoder can not be used. Cast by create()</dd> 
<dt>Error: no decoder for transfer encoding $type.</dt> 
<dd>A decoder for the specified type of transfer encoding is not implemented. Cast by create()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
