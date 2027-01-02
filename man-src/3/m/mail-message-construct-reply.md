---
title: "Mail::Message::Construct::Reply(3)"
name: "mail-message-construct-reply"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-reply/"
description: "Mail::Message::Construct::Reply – reply to a Mail::Message"
---

<p>Mail::Message::Construct::Reply – reply to a Mail::Message</p> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $reply = $message-&gt;reply;
  my $quoted  = $message-&gt;replyPrelude($head-&gt;get('From'));</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the functionality related to creating message replies.</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$obj-&gt;<b>reply</b>(%options)</dt> 
<dd>Start a reply to this message. Some of the header-lines of the original message will be taken. A message-id will be assigned. Some header lines will be updated to facilitate message-thread detection (see Mail::Box::Thread::Manager). <p>You may reply to a whole message or a message part. You may wish to overrule some of the default header settings for the reply immediately, or you may do that later with &quot;set&quot; on the header.</p> <p>Addresses may be specified as string, or a Mail::Address object, or as array of Mail::Address objects.</p> <p>All %options which are not listed below AND start with a capital, will be added as additional headers to the reply message.</p>  <pre> -Option         --Default
  Bcc              undef
  Cc               &lt;'cc' in current&gt;
  From             &lt;'to' in current&gt;
  Message-ID       &lt;uniquely generated&gt;
  Subject          replySubject()
  To               &lt;sender in current&gt;
  body             undef
  group_reply      true
  include          'INLINE'
  max_signature    10
  message_type     Mail::Message
  postlude         undef
  prelude          undef
  quote            '&gt; '
  signature        undef
  strip_signature  qr/^--\s/
    </pre> </dd>
</dl> <dl> 
<dt>Bcc =&gt; $body|$address|\@addresses</dt> 
<dd>Receivers of blind carbon copies: their names will not be published to other message receivers.</dd> 
<dt>Cc =&gt; $body|$address|\@addresses</dt> 
<dd>The carbon-copy receivers, by default a copy of the &quot;Cc&quot; field of the source message.</dd> 
<dt>From =&gt; $body|$address|\@addresses</dt> 
<dd>Your identification, by default taken from the &quot;To&quot; field of the source message.</dd> 
<dt>Message-ID =&gt; $field|$line</dt> 
<dd>Supply a $field or $line as specific message-id for the reply. By default, one is generated for you. If there are no angles around your id, they will be added.</dd> 
<dt>Subject =&gt; $field|$line|CODE</dt> 
<dd>Force the subject line to the specific $field or $line, or the result of the subroutine specified by CODE. The subroutine will be called passing the subject of the original message as only argument. By default, <b>Mail::Message::replySubject()</b> is used.</dd> 
<dt>To =&gt; $body|$address|\@addresses</dt> 
<dd>The destination of your message. By default taken from the &quot;Reply-To&quot; field in the source message. If that field is not present as well, the &quot;From&quot; line is scanned. If they all fail, &quot;undef&quot; is returned by this method: no reply message produced.</dd> 
<dt>body =&gt; $body</dt> 
<dd>Usually, the reply method can create a nice, sufficient message from the source message's body. In case you like more complicated reformatting, you may also create a body yourself first, and pass this on to this &quot;reply&quot; method. Some of the other options to this method will be ignored in this case.</dd> 
<dt>group_reply =&gt; BOOLEAN</dt> 
<dd>Will the people listed in the &quot;Cc&quot; headers (those who received the message where you reply to now) also receive this message as carbon copy?</dd> 
<dt>include =&gt; 'NO'|'INLINE'|'ATTACH'</dt> 
<dd>Must the message where this is a reply to be included in the message? If &quot;NO&quot; then not. With &quot;INLINE&quot; a reply body is composed. &quot;ATTACH&quot; will create a multi-part body, where the original message is added after the specified body. It is only possible to inline textual messages, therefore binary or multipart messages will always be enclosed as attachment.</dd> 
<dt>max_signature =&gt; INTEGER</dt> 
<dd>Passed to &quot;stripSignature&quot; on the body as parameter &quot;max_lines&quot;. Only effective for single-part messages.</dd> 
<dt>message_type =&gt; CLASS</dt> 
<dd>Create a message with the requested type. By default, it will be a Mail::Message. This is correct, because it will be coerced into the correct folder message type when it is added to that folder.</dd> 
<dt>postlude =&gt; $body|\@lines</dt> 
<dd>The @lines which to be added after the quoted reply lines. Create a body for it first. This should not include the signature, which has its own option. The signature will be added after the postlude when the reply is INLINEd.</dd> 
<dt>prelude =&gt; $body|\@lines</dt> 
<dd>The @lines which will be added before the quoted reply lines. If nothing is specified, the result of the <b>replyPrelude()</b> method is taken. When &quot;undef&quot; is specified, no prelude will be added.</dd> 
<dt>quote =&gt; CODE|STRING</dt> 
<dd>Mangle the lines of an &quot;INLINE&quot;d reply with CODE, or by prepending a STRING to each line. The routine specified by CODE is called when the line is in $_. <p>By default, '&gt; ' is added before each line. Specify &quot;undef&quot; to disable quoting. This option is processed after the body has been decoded.</p> </dd> 
<dt>signature =&gt; $body|$message</dt> 
<dd>The signature to be added in case of a multi-part reply. The mime-type of the signature body should indicate this is a used as such. However, in INLINE mode, the body will be taken, a line containing '-- ' added before it, and added behind the epilogue.</dd> 
<dt>strip_signature =&gt; REGEXP|STRING|CODE</dt> 
<dd>Remove the signature of the sender. The value of this parameter is passed to Mail::Message::Body::stripSignature(pattern) unless the source text is not included. The signature is stripped from the message before quoting. <p>When a multipart body is encountered, and the message is included to ATTACH, the parts which look like signatures will be removed. If only one message remains, it will be the added as single attachment, otherwise a nested multipart will be the result. The value of this option does not matter, as long as it is present. See Mail::Message::Body::Multipart.</p> </dd>
</dl> <p>» example:</p>

<pre>  my $reply = $msg-&gt;reply(
    prelude         =&gt; &quot;No spam, please!\n\n&quot;,
    postlude        =&gt; &quot;\nGreetings\n&quot;,
    strip_signature =&gt; 1,
    signature       =&gt; $my_pgp_key,
    group_reply     =&gt; 1,
    'Message-ID'    =&gt; $uuid,               # don't forget the quotes
    'X-Extra'       =&gt; 'additional header',
  );
</pre> <dl> 
<dt>$obj-&gt;<b>replyPrelude</b>( [STRING|$field|$address|\@addrs|\@fields] )</dt> 
<dd>Produces a LIST of lines (usually only one), which will preceed the quoted body of the message. &quot;STRING&quot; must comply to the RFC822 email address specification, and is usually the content of a &quot;To&quot; or &quot;From&quot; header line. If a $field is given, the field's body must be compliant. Without argument --or when the argument is &quot;undef&quot;-- a slightly different line is produced. <p>In case an ARRAY of @addrs or @fields is passed, the first one is taken. This simplified situations where multiple addresses are a allowed.</p> <p>» example: characteristic example of the output</p>  <pre>  On Thu Oct 13 04:54:34 1995, him@example.com wrote:
    </pre> </dd> 
<dt>$any-&gt;<b>replySubject</b>(STRING)</dt> 
<dd>Create a subject for a message which is a reply for this one. This routine tries to count the level of reply in subject field, and transform it into a standard form. Please contribute improvements. <p>» example:</p>  <pre>  subject                 --&gt; Re: subject
  Re: subject             --&gt; Re[2]: subject
  Re[X]: subject          --&gt; Re[X+1]: subject
  subject (Re)            --&gt; Re[2]: subject
  subject (Forw)          --&gt; Re[2]: subject
  &lt;blank&gt;                 --&gt; Re: your mail
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot include reply source as $kind.</dt> 
<dd>Unknown alternative for the &quot;include&quot; option of <b>reply()</b>. Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, and &quot;ATTACH&quot;. Cast by reply()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
