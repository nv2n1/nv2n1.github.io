---
title: "Mail::Message::Body::Nested(3)"
name: "mail-message-body-nested"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body-nested/"
description: "Mail::Message::Body::Nested – body of a message which contains a message"
---

<p>Mail::Message::Body::Nested – body of a message which contains a message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Body::Nested
   is a Mail::Message::Body
   is a Mail::Reporter
   Mail::Message::Body also extends Mail::Reporter
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Message::Body
  if($body-&gt;isNested) {
     my $nest = $body-&gt;nested;
     $nest-&gt;delete;
  }</code></pre><h2>DESCRIPTION</h2>
<p>The body (content) of a message can be stored in various ways. In this manual-page you find the description of extra functionality you have when a message contains a nested message, like &quot;message/rfc822&quot;.</p>
<p>A nested message is different from a multipart message which contains only one element, because a nested message has a full set of message header fields defined by the RFC882, where a part of a multipart has only a few. But because we do not keep track whether all fields are presented, a &quot;Mail::Message::Part&quot; is used anyway.</p>
<p><b>WARNING:</b> Since 2023, at least outlook started to interpret RFC6533 incorrectly. Bodies of type 'message/rfc822' can only be 'nested', but when they (illegally) have Content-Transfer-Encoding, they can now behave like normal message parts (the same as a pdf or image).</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Body.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Body.</p>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Body</dd> 
<dt>overload: <b>'=='</b> numerical comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Body</dd> 
<dt>overload: <b>'@{}'</b> addressed as array</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Body</dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Body</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Body.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Body</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Body  <pre> -Option           --Defined in         --Default
  based_on           Mail::Message::Body  undef
  charset            Mail::Message::Body  'PERL'
  checked            Mail::Message::Body  false
  content_id         Mail::Message::Body  undef
  data               Mail::Message::Body  undef
  description        Mail::Message::Body  undef
  disposition        Mail::Message::Body  undef
  eol                Mail::Message::Body  'NATIVE'
  file               Mail::Message::Body  undef
  filename           Mail::Message::Body  undef
  language           Mail::Message::Body  undef
  message            Mail::Message::Body  undef
  mime_type          Mail::Message::Body  'message/rfc822'
  modified           Mail::Message::Body  false
  nested                                  undef
  transfer_encoding  Mail::Message::Body  'none'
    </pre> </dd>
</dl> <dl> 
<dt>based_on =&gt; $body</dt> 
 
<dt>charset =&gt; $charset|'PERL'|&lt;undef&gt;</dt> 
 
<dt>checked =&gt; BOOLEAN</dt> 
 
<dt>content_id =&gt; STRING</dt> 
 
<dt>data =&gt; \@lines|$text</dt> 
 
<dt>description =&gt; STRING|$field</dt> 
 
<dt>disposition =&gt; STRING|$field</dt> 
 
<dt>eol =&gt; 'CR'|'LF'|'CRLF'|'NATIVE'</dt> 
 
<dt>file =&gt; $file|$handle|$io</dt> 
 
<dt>filename =&gt; $file</dt> 
 
<dt>language =&gt; STRING|\@lang|$field</dt> 
 
<dt>message =&gt; $message</dt> 
 
<dt>mime_type =&gt; STRING|$field|$mime</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 
 
<dt>nested =&gt; $message</dt> 
<dd>The $message which is encapsulated within this body.</dd> 
<dt>transfer_encoding =&gt; STRING|$field</dt> 

</dl> <p>» example:</p>

<pre>  my $msg   = $folder-&gt;message(3);
  my $encaps= Mail::Message::Body::Nested-&gt;new(nested =&gt; $msg);
  # The body will be coerced into a message, which lacks a few
  # lines but we do not bother.
  my $intro = Mail::Message::Body-&gt;new(data =&gt; ...);
  my $body  = Mail::Message::Body::Nested-&gt;new(nested  =&gt; $intro);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>charsetDetectAlgorithm</b>( [CODE|undef|METHOD] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Body::Encode</dd>
</dl> <h3>Constructing a body</h3>
<p>Extends &quot;Constructing a body&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>attach</b>(@messages, %options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>charsetDetect</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>check</b>()</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>concatenate</b>(@components)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>decoded</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>encode</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>encoded</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>eol</b>( ['CR'|'LF'|'CRLF'|'NATIVE'] )</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>foreachLine</b>((CODE))</dt> 
<dd>It is NOT possible to call some code for each line of a nested because that would damage the header of the encapsulated message Improves base, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>stripSignature</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>unify</b>($body)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd>
</dl> <h3>The body</h3>
<p>Extends &quot;The body&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>isNested</b>()</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>partNumberOf</b>($part)</dt> 
<dd>Inherited, see &quot;The body&quot; in Mail::Message::Body</dd>
</dl> <h3>About the payload</h3>
<p>Extends &quot;About the payload&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>checked</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>contentId</b>( [STRING|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>description</b>( [STRING|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>disposition</b>( [STRING|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>dispositionFilename</b>( [$directory] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isBinary</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isText</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>language</b>( [@langs|\@langs|$langs|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>mimeType</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>transferEncoding</b>( [STRING|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>type</b>( [STRING|$field] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body</dd>
</dl> <h3>Access to the payload</h3>
<p>Extends &quot;Access to the payload&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>forNested</b>(CODE)</dt> 
<dd>Execute the &quot;CODE&quot; for the nested message. This returns a new nested body object. Returns &quot;undef&quot; when the &quot;CODE&quot; returns &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>nested</b>()</dt> 
<dd>Returns the Mail::Message::Part message which is enclosed within this body.</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>printEscapedFrom</b>($fh)</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>stripTrailingNewline</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$any-&gt;<b>addTransferEncHandler</b>( $name, &lt;$class|$object&gt; )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>contentInfoFrom</b>($head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>contentInfoTo</b>($head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>fileLocation</b>( [$begin, $end] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>getTransferEncHandler</b>($type)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>moveLocation</b>( [$distance] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>read</b>( $parser, $head, $bodytype, [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Body.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Content-Transfer-Encoding '$te' requires explicit charset, defaulted to utf-8.</dt> 
<dd>Cast by encode()</dd> 
<dt>Error: cannot concatenate element $which</dt> 
<dd>Cast by concatenate()</dd> 
<dt>Fault: cannot open $file to write body: $!</dt> 
<dd>Cast by write()</dd> 
<dt>Warning: charset '$name' is not known.</dt> 
<dd>The encoding or decoding of a message body encounters a character set which is not understood by Perl's Encode module. Cast by encode()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: data not convertible to a message (type is $class)</dt> 
<dd>Cast by new()</dd> 
<dt>Fault: error closing $file after write body: $!</dt> 
<dd>Cast by write()</dd> 
<dt>Warning: no decoder defined for transfer encoding '$encoding'.</dt> 
<dd>The data (message body) is encoded in a way which is not currently understood, therefore no decoding (or recoding) can take place. Cast by encode()</dd> 
<dt>Warning: no encoder defined for transfer encoding '$encoding'.</dt> 
<dd>The data (message body) has been decoded, but the required encoding is unknown. The decoded data is returned. Cast by encode()</dd> 
<dt>Error: no filename parameter for <b>write()</b> body.</dt> 
<dd>Cast by write()</dd> 
<dt>Error: part number needs multi-part or nested.</dt> 
<dd>Cast by partNumberOf()</dd> 
<dt>Error: unknown line terminator '$eol'.</dt> 
<dd>Cast by eol()</dd> 
<dt>Error: you cannot use foreachLine on a nested.</dt> 
<dd><b>foreachLine()</b> should be used on decoded message bodies only, because it would modify the header of the encapsulated message. which is clearly not acceptable. Cast by foreachLine()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
