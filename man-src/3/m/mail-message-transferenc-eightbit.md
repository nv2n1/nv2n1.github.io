---
title: "Mail::Message::TransferEnc::EightBit(3)"
name: "mail-message-transferenc-eightbit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-transferenc-eightbit/"
description: "Mail::Message::TransferEnc::EightBit – encode/decode 8bit message bodies"
---

<p>Mail::Message::TransferEnc::EightBit – encode/decode 8bit message bodies</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::TransferEnc::EightBit
   is a Mail::Message::TransferEnc
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(transfer =&gt; '8bit');</code></pre><h2>DESCRIPTION</h2>
<p>Encode or decode message bodies for 8bit transfer encoding. This is only very little encoding. According to the specs:</p>
<p>RFC-2045 Section 2.8 defines legal `8bit' data:</p>

<pre>  &quot;8bit data&quot; refers to data that is all represented as relatively
  short lines with 998 octets or less between CRLF line separation
  sequences [RFC-821]), but octets with decimal values greater than 127
  may be used.  As with &quot;7bit data&quot; CR and LF octets only occur as part
  of CRLF line separation sequences and no NULs are allowed.
</pre>
<p>As you can safely conclude: decoding of these bodies is no work at all.</p>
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
