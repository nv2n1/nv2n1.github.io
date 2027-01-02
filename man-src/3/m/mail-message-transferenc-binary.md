---
title: "Mail::Message::TransferEnc::Binary(3)"
name: "mail-message-transferenc-binary"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-transferenc-binary/"
description: "Mail::Message::TransferEnc::Binary – encode/decode binary message bodies"
---

<p>Mail::Message::TransferEnc::Binary – encode/decode binary message bodies</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::TransferEnc::Binary
   is a Mail::Message::TransferEnc
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(transfer =&gt; 'binary');</code></pre><h2>DESCRIPTION</h2>
<p>Encode or decode message bodies for binary transfer encoding. This is totally no encoding.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::TransferEnc.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::TransferEnc.</p> <h2>DIAGNOSTICS</h2>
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
