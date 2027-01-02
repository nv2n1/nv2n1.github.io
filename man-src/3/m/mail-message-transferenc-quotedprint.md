---
title: "Mail::Message::TransferEnc::QuotedPrint(3)"
name: "mail-message-transferenc-quotedprint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-transferenc-quotedprint/"
description: "Mail::Message::TransferEnc::QuotedPrint – handle quoted-printable message bodies"
---

<p>Mail::Message::TransferEnc::QuotedPrint – handle quoted-printable message bodies</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::TransferEnc::QuotedPrint
   is a Mail::Message::TransferEnc
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(transfer =&gt; 'quoted-printable');</code></pre><h2>DESCRIPTION</h2>
<p>Encode and decode message bodies for quoted-printable transfer encoding. The Quoted-Printable encoding is intended to represent data that largely consists of bytes that correspond to printable characters in the ASCII character set. Non-printable characters (as defined by English Americans) are represented by a triplet consisting of the character &quot;=&quot; followed by two hexadecimal digits.</p>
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
<dd>Decoding is tricky, and not without loss of information. Lines will stay separate lines, although they might have been joined before the encoding split them up. Characters which are not printable will be replaced by their octal value, and carriage returns (“&quot;=0D&quot;”) at end of line are removed. Improves base, see &quot;Encoding&quot; in Mail::Message::TransferEnc  <pre> -Option     --Defined in                --Default
  result_type  Mail::Message::TransferEnc  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>encode</b>($body, %options)</dt> 
<dd>Encoding is to quoted-printable is a careful process: All characters outside the normal printing range, and including “&quot;=&quot;” are encoded. They are translated into a “&quot;=&quot;” followed by a two digit hex of the ascii value of the character. The same treatment is for white-spaces at the end of a line. <p>The lines which are constructed which must be 76 characters max, not broken on encoded characters. Improves base, see &quot;Encoding&quot; in Mail::Message::TransferEnc</p>  <pre> -Option     --Defined in                --Default
  result_type  Mail::Message::TransferEnc  &lt;type of source body&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 

</dl>  <h3>Error handling</h3>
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
