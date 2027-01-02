---
title: "Mail::Message::TransferEnc(3)"
name: "mail-message-transferenc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-transferenc/"
description: "Mail::Message::TransferEnc – message transfer encoder/decoder"
---

<p>Mail::Message::TransferEnc – message transfer encoder/decoder</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::TransferEnc
   is a Mail::Reporter
 Mail::Message::TransferEnc is extended by
   Mail::Message::TransferEnc::Base64
   Mail::Message::TransferEnc::Binary
   Mail::Message::TransferEnc::EightBit
   Mail::Message::TransferEnc::QuotedPrint
   Mail::Message::TransferEnc::SevenBit
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(transfer =&gt; 'base64');</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base for various encoders and decoders, which are used during transport of the message. These packages, and all which are derived, are invoked by the message's <b>Mail::Message::decoded()</b> and <b>Mail::Message::encode()</b> methods:</p>

<pre>  my $message = $folder-&gt;message(3);
  my $decoded_body = $message-&gt;decoded;
  my $encoded_body = $message-&gt;encode(transfer =&gt; 'base64');
</pre>
<p>Rules for transfer encodings are specified in RFC4289. The full list of permissible content transfer encodings can be found at &lt;https://www.iana.org/assignments/transfer-encodings/transfer-encodings.xhtml&gt;</p>
<p>The following coders/decoders are currently supported (April 2025, the full list at IANA):</p>
<ul> <li>Mail::Message::TransferEnc::Base64 <p>&quot;base64&quot; for binary information.</p> </li> <li>Mail::Message::TransferEnc::SevenBit <p>&quot;7bit&quot; for plain old ASCII characters only.</p> </li> <li>Mail::Message::TransferEnc::EightBit <p>&quot;8bit&quot; for extended character set data, not encoded.</p> </li> <li>Mail::Message::TransferEnc::QuotedPrint <p>&quot;quoted-printable&quot; encdoded extended character set data.</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>The Encoder</h3>
<dl> 
<dt>$class-&gt;<b>addTransferEncoder</b>($type, $class)</dt> 
<dd>Adds one new encoder to the list known by the Mail::Box suite. The $type is found in the message's header in the &quot;Content-Transfer-Encoding&quot; field.</dd> 
<dt>$obj-&gt;<b>create</b>($type, %options)</dt> 
<dd>Create a new coder/decoder based on the required type.</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>The name of the encoder. Case is not significant.</dd>
</dl> <h3>Encoding</h3>
<dl> 
<dt>$obj-&gt;<b>check</b>($body, %options)</dt> 
<dd>Check whether the body is correctly encoded. If so, the body reference is returned with the &quot;checked&quot; flag set. Otherwise, a new object is created and returned.  <pre> -Option     --Default
  result_type  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 
<dd>The type of the body to be produced, when the checker decides to return modified data.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>decode</b>($body, %options)</dt> 
<dd>Use the encoder to decode the content of $body. A new body is returned.  <pre> -Option     --Default
  result_type  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 
<dd>The type of the body to be produced, when the decoder decides to return modified data.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>encode</b>($body, %options)</dt> 
<dd>Use the encoder to encode the content of $body.  <pre> -Option     --Default
  result_type  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 
<dd>The type of the body to be produced, when the decoder decides to return modified data.</dd>
</dl>  <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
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
