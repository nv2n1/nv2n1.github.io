---
title: "Mail::Message::Construct::Forward(3)"
name: "mail-message-construct-forward"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-forward/"
description: "Mail::Message::Construct::Forward – forwarding a Mail::Message"
---

<p>Mail::Message::Construct::Forward – forwarding a Mail::Message</p> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $forward = $message-&gt;forward(To =&gt; 'you');
  $forward-&gt;send;</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the functionality related to creating forwarded messages.</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$obj-&gt;<b>forward</b>(%options)</dt> 
<dd>Forward the content of this message. The body of the message to be forwarded is encapsulated in some accompanying text (if you have no wish for that, than &quot;bounce&quot; is your choice). A Mail::Message object is returned on success. <p>You may forward a whole message, but also message parts. You may wish to overrule some of the default header settings for the reply immediately, or you may do that later with &quot;set&quot; on the header.</p> <p>When a multi-part body is encountered, and the message is included to ATTACH, the parts which look like signatures will be removed. If only one message remains, it will be the added as single attachment, otherwise a nested multipart will be the result. The value of this option does not matter, as long as it is present. See &quot;Mail::Message::Body::Multipart&quot;.</p>  <pre> -Option    --Default
  Bcc         undef
  Cc          undef
  Date        &lt;now&gt;
  From        &lt;'to' in current&gt;
  Message-ID  &lt;uniquely generated&gt;
  Subject     forwardSubject()
  To          &lt;required&gt;
  body        undef
  include     &lt;if body then 'NO' else C&lt;'INLINE'&gt;&gt;
  preamble    constructed from prelude and postlude
  signature   undef
    </pre> </dd>
</dl> <dl> 
<dt>Bcc =&gt; $field|$string|$address|\@addresses</dt> 
<dd>Receivers of blind carbon copies: their names will not be published to other message receivers.</dd> 
<dt>Cc =&gt; $field|$string|$address|\@addresses</dt> 
<dd>The carbon-copy receivers, by default none.</dd> 
<dt>Date =&gt; $field|$date</dt> 
<dd>The content of the Date field to be used in the message sent. By default, the correctly formatted timestamp of 'now' is added.</dd> 
<dt>From =&gt; $field|$string|$address|\@addresses</dt> 
<dd>Your identification, by default taken from the &quot;To&quot; field of the source message.</dd> 
<dt>Message-ID =&gt; $msgid</dt> 
<dd>Supply a STRING as specific message-id for the forwarded message. By default, one is generated for you. If there are no angles around your id, they will be added.</dd> 
<dt>Subject =&gt; $field|$string|CODE</dt> 
<dd>Force the subject line to the specific $field, $string, or the result of the subroutine specified by CODE. The subroutine will be called passing the subject of the original message as only argument. By default, the <b>forwardSubject()</b> method is used.</dd> 
<dt>To =&gt; $field|$string|$address|\@addresses</dt> 
<dd>The destination of your message. Obligatory. The addresses may be specified as string, a Mail::Address object, or as ARRAY of Mail::Address objects.</dd> 
<dt>body =&gt; $body</dt> 
<dd>If you specify a fully prepared $body object, it will be used as forwarded message contents. In this case, only the headers are constructed for you.</dd> 
<dt>include =&gt; 'NO'|'INLINE'|'ATTACH'|'ENCAPSULATE'</dt> 
<dd>Must the message where this is a reply to be included in the message? When &quot;INLINE&quot; is given, you may pass the options of <b>forwardInline()</b> as well. <p>In many applications, the forward option &quot;as attachment&quot; results in a structure which is produced when this option is set to &quot;ENCAPSULATE&quot;. Their default behavior is usually &quot;INLINE&quot;.</p> <p>It is only possible to inline textual messages, therefore binary or multi-part messages will always be enclosed as attachment. Read the details in section &quot;Creating a forward&quot;.</p> </dd> 
<dt>preamble =&gt; $string|$body</dt> 
<dd>Part which is attached before the forwarded message. If no preamble is given, then it is constructed from the prelude and postlude. When these are also not present, you will still get a one liner: the result of <b>forwardPrelude()</b></dd> 
<dt>signature =&gt; $body|$message</dt> 
<dd>The signature to be added in case of a multi-part forward. The mime-type of the signature body should indicate this is a used as such. However, in INLINE mode, the body will be taken, a line containing '-- ' added before it, and added behind the epilogue.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>forwardAttach</b>(%options)</dt> 
<dd>Forward the message as <i>flat</i> attachment to the specified &quot;preamble&quot;. You can specify all options available to forward(), although a &quot;preamble&quot; which is provided as body object is required, and any specified &quot;body&quot; is ignored.  <pre> -Option  --Default
  preamble  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>preamble =&gt; $body|$part</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>forwardEncapsulate</b>(%options)</dt> 
<dd>Like <b>forwardAttach()</b>, but in this case the original message is first encapsulated as nested message in a Mail::Message::Body::Nested, and then joint into a multipart. <p>You can specify all options available to forward(), although a &quot;preamble&quot; which is provided as body object is required, and any specified &quot;body&quot; is ignored. Signatures are not stripped. Signatures are not stripped.</p>  <pre> -Option  --Default
  preamble  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>preamble =&gt; $body|$part</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>forwardInline</b>(%options)</dt> 
<dd>This method is equivalent in behavior to <b>forward()</b> with the option &quot;include&quot; set to 'INLINE'. You can specify most of the fields which are available to <b>forward()</b> except &quot;include&quot; and &quot;body&quot;.  <pre> -Option         --Default
  is_attached      &quot;[The forwarded message is attached]\n&quot;
  max_signature    10
  postlude         undef
  prelude          undef
  quote            undef
  strip_signature  qr/^--\s/
    </pre> </dd>
</dl> <dl> 
<dt>is_attached =&gt; $text</dt> 
<dd>A forward on binary messages can not be inlined. Therefore, they are automatically translated into an attachment, as made by <b>forwardAttach()</b>. The obligatory preamble option to that method may be specified as option to this method, to be used in case of such a forward of a binary, but is otherwise constructed from the prelude, the value of this option, and the postlude.</dd> 
<dt>max_signature =&gt; INTEGER</dt> 
<dd>Passed to Mail::Message::Body::stripSignature(max_lines). Only effective for single-part messages.</dd> 
<dt>postlude =&gt; $body</dt> 
<dd>The line(s) which to be added after the quoted reply lines. Create a body for it first. This should not include the signature, which has its own option. The signature will be added after the postlude when the forwarded message is &quot;INLINE&quot;d.</dd> 
<dt>prelude =&gt; $body</dt> 
<dd>The line(s) which will be added before the quoted forwarded lines. If nothing is specified, the result of the <b>forwardPrelude()</b> method is used. When &quot;undef&quot; is specified, no prelude will be added. <p>Be not confused with the &quot;preamble&quot;, which specifies the whole first part of the constructed message: the prelude will become the start of such part.</p> </dd> 
<dt>quote =&gt; CODE|$leader</dt> 
<dd>Mangle the lines of an &quot;INLINE&quot;d reply with CODE, or by prepending a $leader characters to each line. The routine specified by CODE is called when the line is in $_. <p>By default, nothing is added before each line. This option is processed after the body has been decoded.</p> </dd> 
<dt>strip_signature =&gt; REGEXP|STRING|CODE</dt> 
<dd>Remove the signature of the sender. The value of this parameter is passed to Mail::Message::Body::stripSignature(pattern), unless the source text is not included. The signature is stripped from the message before quoting.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>forwardNo</b>(%options)</dt> 
<dd>Construct a forward, where the whole body of the message is already constructed. That complex body is usually produced in <b>forwardInline()</b>, <b>forwardAttach()</b>, or <b>forwardEncapsulate()</b>. <p>The %options are the same as for forward() except that &quot;body&quot; is required. Some other options, like &quot;preamble&quot;, are ignored.</p>  <pre> -Option--Default
  body    &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; $body</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>forwardPostlude</b>()</dt> 
<dd>Added after the forwarded message. <p>» example:</p>  <pre>  ---- END forwarded message
    </pre> </dd> 
<dt>$obj-&gt;<b>forwardPrelude</b>()</dt> 
<dd>Create a few lines to be included before the forwarded message content. The return is an array of lines. <p>» example:</p>  <pre>  ---- BEGIN forwarded message
  From: him@somewhere.else.nl (Original Sender)
  To: me@example.com (Me the receiver)
  Cc: the.rest@world.net
  Date: Wed, 9 Feb 2000 15:44:05 -0500
  &lt;blank line&gt;
    </pre> </dd> 
<dt>$obj-&gt;<b>forwardSubject</b>(STRING)</dt> 
<dd>Create a subject for a message which is a forward from this one. This routine tries to count the level of reply in subject field, and transform it into a standard form. Please contribute improvements. <p>» example:</p>  <pre>  subject                 --&gt; Forw: subject
  Re: subject             --&gt; Forw: Re: subject
  Re[X]: subject          --&gt; Forw: Re[X]: subject
  &lt;blank&gt;                 --&gt; Forwarded
    </pre> </dd>
</dl> <h2>DETAILS</h2> <h3>Creating a forward</h3>
<p>The main difference between <b>bounce()</b> and <b>forward()</b> is the reason for message processing. The <i>bounce</i> has no intention to modify the content of message: the same information is passed-on to someplace else. This may mean some conversions, but for instance, the Message-ID does not need to be changed.</p>
<p>The purpose of <b><i>forward()</i></b><i></i> is to pass on information which is modified: annotated or reduced. The information is not sent back to the author of the original message (which is implemented by <b>reply()</b>), but to someone else.</p>
<p>So: some information comes in, is modified, and than forwarded to someone else. Currently, there are four ways to get the original information included, which are explained in the next sections.</p>
<p>After the creation of the forward, you may want to <b>rebuild()</b> the message to remove unnecessary complexities. Of course, that is not required.</p>
<p><i>forward, specify a body</i></p>
<p>When you specify forward(body), you have created your own body object to be used as content of the forwarded message. This implies that forward(include) is 'NO': no automatic generation of the forwarded body.</p>
<p><i>forward, inline the original</i></p>
<p>The forward(include) is set to 'INLINE' (the default) This is the most complicated situation, but most often used by MUAs: the original message is inserted textually in the new body. You can set-up automatic stripping of signatures, the way of encapsulation, and texts which should be added before and after the encapsulated part.</p>
<p>However, the result may not always be what you expect. For instance, some people use very long signatures which will not be automatically stripped because the pass the threshold. So, you probably need some manual intervention after the message is created and before it is sent.</p>
<p>When a binary message is encountered, inlining is impossible. In that case, the message is treated as if 'ENCAPSULATE' was requested.</p>
<p><i>forward, attach the original</i></p>
<p>When forward(include) is explicitly set to 'ATTACH' the result will be a multipart which contains two parts. The first part will be your message, and the second the body of the original message.</p>
<p>This means that the headers of the forwarded message are used for the new message, and detached from the part which now contains the original body information. Content related headers will (of course) still be part of that part, but lines line &quot;To&quot; and &quot;Subject&quot; will not be stored with that part.</p>
<p>As example of the structural transformation:</p>

<pre>  # code: $original-&gt;printStructure;
  multipart/alternative: The source message
    text/plain: content in raw text
    text/html: content as html
  # code: $fwd = $original-&gt;forward(include =&gt; 'ATTACH');
  # code: $fwd-&gt;printStructure
  multipart/mixed: The source message
    text/plain: prelude/postlude/signature
    multipart/alternative
      text/plain: content in raw text
      text/html: content as html
</pre>
<p><i>forward, encapsulate the original</i></p>
<p>When forward(include) is explicitly set to 'ENCAPSULATE', then the original message is left in-tact as good as possible. The lines of the original message are used in the main message header but also enclosed in the part header.</p>
<p>The encapsulation is implemented using a nested message, content type &quot;message/rfc822&quot;. As example of the structural transformation:</p>

<pre>  # code: $original-&gt;printStructure;
  multipart/alternative: The source message
    text/plain: content in raw text
    text/html: content as html
  # code: $fwd = $original-&gt;forward(include =&gt; 'ENCAPSULATE');
  # code: $fwd-&gt;printStructure
  multipart/mixed: The source message
    text/plain: prelude/postlude/signature
    message/rfc822
       multipart/alternative: The source message
          text/plain: content in raw text
          text/html: content as html
</pre>
<p>The message structure is much more complex, but no information is lost. This is probably the reason why many MUAs use this when the forward an original message as attachment.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot include forward source as $kind.</dt> 
<dd>Unknown alternative for the forward(include). Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, &quot;ATTACH&quot;, and &quot;ENCAPSULATE&quot;. Cast by forward()</dd> 
<dt>Error: method forwardAttach requires a preamble.</dt> 
<dd>Cast by forwardAttach()</dd> 
<dt>Error: method forwardEncapsulate requires a preamble.</dt> 
<dd>Cast by forwardEncapsulate()</dd> 
<dt>Error: method forwardNo requires a To.</dt> 
<dd>Cast by forwardNo()</dd> 
<dt>Error: method forwardNo requires a body.</dt> 
<dd>Cast by forwardNo()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
