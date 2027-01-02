---
title: "Mail::Message::Part(3)"
name: "mail-message-part"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-part/"
description: "Mail::Message::Part – a part of a message, but a message by itself"
---

<p>Mail::Message::Part – a part of a message, but a message by itself</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Part
   is a Mail::Message
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $message = ...;
  if($message-&gt;isMultipart) {
     my Mail::Message::Part $part;
     foreach $part ($message-&gt;body-&gt;parts) {
        $part-&gt;print(\*OUT);
        my $attached_head = $part-&gt;head;
        my $attached_body = $part-&gt;body;      # encoded as read
        my $attached_body = $part-&gt;decoded;   # transfer-encoding removed
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Mail::Message::Part&quot; object contains a message which is included in the body of another message. For instance <i>attachments</i> are <i>parts</i>.</p>
<p>READ Mail::Message FIRST. A part is a special message: it has a reference to its parent message, and will usually not be sub-classed into mail folder specific variants.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a message part. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Defined in     --Default
  body        Mail::Message    undef
  body_type   Mail::Message    Mail::Message::Body::Lines
  container                    &lt;required&gt;
  deleted     Mail::Message    false
  field_type  Mail::Message    undef
  head        Mail::Message    &lt;empty header&gt;
  head_type   Mail::Message    Mail::Message::Head::Complete
  labels      Mail::Message    +{}
  messageId   Mail::Message    undef
  message_id  Mail::Message    undef
  modified    Mail::Message    false
  trusted     Mail::Message    false
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; $object</dt> 
 
<dt>body_type =&gt; $class</dt> 
 
<dt>container =&gt; BODY</dt> 
<dd>Reference to the parental Mail::Message::Body object where this part is a member of. That object may be a Mail::Message::Body::Multipart or a Mail::Message::Body::Nested.</dd> 
<dt>deleted =&gt; BOOLEAN</dt> 
 
<dt>field_type =&gt; $class</dt> 
 
<dt>head =&gt; $object</dt> 
 
<dt>head_type =&gt; $class</dt> 
 
<dt>labels =&gt; \@pairs|\%settings</dt> 
 
<dt>messageId =&gt; $id</dt> 
 
<dt>message_id =&gt; $id</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>bodyType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>fieldType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>headType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd>
</dl> <h3>Constructing a message</h3>
<p>Extends &quot;Constructing a message&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>bounce</b>( [&lt;$rg_object|%options&gt;] )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Bounce</dd> 
<dt>$class-&gt;<b>build</b>( [$message|$part|$body], @fields, %options )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build</dd> 
<dt>$class-&gt;<b>buildFromBody</b>($body, $container, $headers)</dt> 
<dd>Shape a message part around a $body. Bodies have information about their content in them, which is used to construct a header for the message. Next to that, more $headers can be specified. No headers are obligatory. No extra headers are fabricated automatically. Improves base, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build <p>» example:</p>  <pre>  my $multi = Mail::Message::Body::Multipart-&gt;new;
  my $part  = Mail::Message::Part-&gt;buildFromBody($body, $multi);
    </pre> </dd> 
<dt>$obj-&gt;<b>forward</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardAttach</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardEncapsulate</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardInline</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardNo</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardPostlude</b>()</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardPrelude</b>()</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$obj-&gt;<b>forwardSubject</b>(STRING)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Forward</dd> 
<dt>$class-&gt;<b>read</b>($fh|$text|\$text|\@lines, %options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Read</dd> 
<dt>$obj-&gt;<b>rebuild</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Rebuild</dd> 
<dt>$obj-&gt;<b>reply</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply</dd> 
<dt>$obj-&gt;<b>replyPrelude</b>( [STRING|$field|$address|\@addrs|\@fields] )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply</dd> 
<dt>$any-&gt;<b>replySubject</b>(STRING)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply</dd>
</dl> <h3>The message</h3>
<p>Extends &quot;The message&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>container</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isDummy</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isPart</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>partNumber</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>printEscapedFrom</b>($fh)</dt> 
<dd>Prints the message part, but all lines which start with 'From ' will get a leading &gt;. See <b>Mail::Message::Body::printEscapedFrom()</b>.</dd> 
<dt>$obj-&gt;<b>send</b>( [$mailer], %options )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>toplevel</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>write</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd>
</dl> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>bcc</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>cc</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>date</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>destinations</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>from</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>get</b>($fieldname)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>guessTimestamp</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>head</b>( [$head] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>sender</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>study</b>($fieldname)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>subject</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>timestamp</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>to</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd>
</dl> <h3>The body</h3>
<p>Extends &quot;The body&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>body</b>( [$body] )</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>contentType</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>decoded</b>(%options)</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>encode</b>(%options)</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isNested</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>parts</b>( [&lt;'ALL'|'ACTIVE'|'DELETED'|'RECURSE'|$filter&gt;] )</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message</dd>
</dl> <h3>Flags</h3>
<p>Extends &quot;Flags&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>delete</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>deleted</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isDeleted</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>label</b>($label|PAIRS)</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>labels</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>labelsToStatus</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>statusToLabels</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd>
</dl> <h3>The whole message as text</h3>
<p>Extends &quot;The whole message as text&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>printStructure</b>( [$fh|undef],[$indent] )</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clonedFrom</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>coerce</b>( &lt;$body|$message&gt;, $multipart, @headers )</dt> 
<dd>Transforms a $body or $message to a real message part. The $multipart refers to the parental body. <p>When a $body is specified, extra @headers can be supplied as well. Bodies are coerced into message parts by calling <b>buildFromBody()</b>. If you specify a $message residing in a folder, this message will automatically be cloned. Improves base, see &quot;Internals&quot; in Mail::Message</p> </dd> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>readBody</b>( $parser, $head, [$bodytype] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>readFromParser</b>( $parser, [$bodytype] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>readHead</b>( $parser, [$class] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>recursiveRebuildPart</b>($part, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Construct::Rebuild</dd> 
<dt>$obj-&gt;<b>storeBody</b>($body)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>takeMessageId</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Message::Construct</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$any-&gt;<b>shortSize</b>( [$value] )</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>shortString</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>destruct</b>()</dt> 
<dd>Message parts can not be destructed per part: only whole messages can be forcefully freed from memory. Of course, you can <b>delete()</b> separate parts, which only sets a flag not to write a part again. Furthermore, you may cosider <b>rebuild()</b> to get rit of deleted parts. Improves base, see &quot;Cleanup&quot; in Mail::Message</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot include forward source as $kind.</dt> 
<dd>Unknown alternative for the forward(include). Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, &quot;ATTACH&quot;, and &quot;ENCAPSULATE&quot;. Cast by forward()</dd> 
<dt>Error: No default mailer found to send message.</dt> 
<dd>The message <b>send()</b> mechanism had not enough information to automatically find a mail transfer agent to sent this message. Specify a mailer explicitly using the &quot;via&quot; options. Cast by send()</dd> 
<dt>Error: cannot include reply source as $kind.</dt> 
<dd>Unknown alternative for the &quot;include&quot; option of <b>reply()</b>. Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, and &quot;ATTACH&quot;. Cast by reply()</dd> 
<dt>Error: cannot read message from a $source.</dt> 
<dd>Cast by read()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: method bounce requires To, Cc, or Bcc.</dt> 
<dd>The message <b>bounce()</b> method forwards a received message off to someone else without modification; you must specified it's new destination. If you have the urge not to specify any destination, you probably are looking for <b>reply()</b>. When you wish to modify the content, use <b>forward()</b>. Cast by bounce()</dd> 
<dt>Error: method forwardAttach requires a preamble.</dt> 
<dd>Cast by forwardAttach()</dd> 
<dt>Error: method forwardEncapsulate requires a preamble.</dt> 
<dd>Cast by forwardEncapsulate()</dd> 
<dt>Error: method forwardNo requires a To.</dt> 
<dd>Cast by forwardNo()</dd> 
<dt>Error: method forwardNo requires a body.</dt> 
<dd>Cast by forwardNo()</dd> 
<dt>Error: no container specified for part.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: no rebuild rule $name defined.</dt> 
<dd>Cast by rebuild()</dd> 
<dt>Error: only <b>build()</b> Mail::Message's; they are not in a folder yet.</dt> 
<dd>You may wish to construct a message to be stored in a some kind of folder, but you need to do that in two steps. First, create a normal Mail::Message, and then add it to the folder. During this <b>Mail::Box::addMessage()</b> process, the message will get <b>coerce()</b>-d into the right message type, adding storage information and the like. Cast by build()</dd> 
<dt>Error: select parts via '$what'?</dt> 
<dd>Cast by parts()</dd> 
<dt>Warning: skipped unknown key '$key' in build.</dt> 
<dd>Cast by build()</dd> 
<dt>Error: you cannot destruct message parts, only whole messages.</dt> 
<dd>Message parts can not be destructed per part: only whole messages can be forcefully freed from memory. Consider <b>delete()</b> or <b>rebuild()</b>. Cast by destruct()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
