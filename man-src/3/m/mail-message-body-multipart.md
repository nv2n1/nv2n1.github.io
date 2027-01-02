---
title: "Mail::Message::Body::Multipart(3)"
name: "mail-message-body-multipart"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body-multipart/"
description: "Mail::Message::Body::Multipart – body of a message with attachments"
---

<p>Mail::Message::Body::Multipart – body of a message with attachments</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Body::Multipart
   is a Mail::Message::Body
   is a Mail::Reporter
   Mail::Message::Body also extends Mail::Reporter
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Message::Body
  if($body-&gt;isMultipart) {
     my @attachments = $body-&gt;parts;
     my $attachment3 = $body-&gt;part(2);
     my $before      = $body-&gt;preamble;
     my $after       = $body-&gt;epilogue;
     $body-&gt;part(1)-&gt;delete;
  }</code></pre><h2>DESCRIPTION</h2>
<p>The body (content) of a message can be stored in various ways. In this manual-page you find the description of extra functionality you have when a message contains attachments (parts).</p>
<p>The number of multipart alternatives is growing. A full list is maintained by IANA af &lt;https://www.iana.org/assignments/media-types/media-types.xhtml#multipart&gt;</p>
<ul> <li>multipart/mixed</li> <li>multipart/alternative</li> <li>multipart/related</li> <li>multipart/report, RFC6522</li> <li>multipart/signed, RFC1847</li> <li>multipart/encrypted</li> <li>multipart/multilingual, RFC8255 (unused)</li>
</ul>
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
  boundary                                undef
  charset            Mail::Message::Body  'PERL'
  checked            Mail::Message::Body  false
  content_id         Mail::Message::Body  undef
  data               Mail::Message::Body  undef
  description        Mail::Message::Body  undef
  disposition        Mail::Message::Body  undef
  eol                Mail::Message::Body  'NATIVE'
  epilogue                                ''
  file               Mail::Message::Body  undef
  filename           Mail::Message::Body  undef
  language           Mail::Message::Body  undef
  message            Mail::Message::Body  undef
  mime_type          Mail::Message::Body  'multipart/mixed'
  modified           Mail::Message::Body  false
  parts                                   undef
  preamble                                undef
  transfer_encoding  Mail::Message::Body  'none'
    </pre> </dd>
</dl> <dl> 
<dt>based_on =&gt; $body</dt> 
 
<dt>boundary =&gt; $separator</dt> 
<dd>The $separator string to be used between parts of the message. This separator must be unique in case the message contains nested multiparts (which are not unusual). If &quot;undef&quot;, a nice unique boundary will be generated.</dd> 
<dt>charset =&gt; $charset|'PERL'|&lt;undef&gt;</dt> 
 
<dt>checked =&gt; BOOLEAN</dt> 
 
<dt>content_id =&gt; STRING</dt> 
 
<dt>data =&gt; \@lines|$text</dt> 
 
<dt>description =&gt; STRING|$field</dt> 
 
<dt>disposition =&gt; STRING|$field</dt> 
 
<dt>eol =&gt; 'CR'|'LF'|'CRLF'|'NATIVE'</dt> 
 
<dt>epilogue =&gt; $body|$text</dt> 
<dd>The text which is included in the main body after the final boundary. This is usually empty, and has no meaning. <p>Provide a $body object or plain $text (which will automatically translated into a &quot;text/plain&quot; body).</p> </dd> 
<dt>file =&gt; $file|$handle|$io</dt> 
 
<dt>filename =&gt; $file</dt> 
 
<dt>language =&gt; STRING|\@lang|$field</dt> 
 
<dt>message =&gt; $message</dt> 
 
<dt>mime_type =&gt; STRING|$field|$mime</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 
 
<dt>parts =&gt; [$message, $body, ...]</dt> 
<dd>Specifies an initial list of parts in this body. These may be full $message objects, or $body objects which will be transformed into messages before use. Each message is coerced into a Mail::Message::Part object. <p>MIME::Entity and Mail::Internet objects are acceptable in the list, because they are coercible into Mail::Message::Part's. Values of &quot;undef&quot; will be skipped silently.</p> </dd> 
<dt>preamble =&gt; $body|$text</dt> 
<dd>The $text which is included in the body before the first part. It is common use to include a text to warn the user that the message is a multipart. However, this was useful in earlier days: most mail agents are very capable in warning the user themselves. <p>Provide a $body object or plain $text (which will automatically translated into a &quot;text/plain&quot; body).</p> </dd> 
<dt>transfer_encoding =&gt; STRING|$field</dt> 

</dl> <p>» example:</p>

<pre>  my $intro = Mail::Message::Body-&gt;new(data =&gt; ['part one']);
  my $pgp   = Mail::Message::Body-&gt;new(data =&gt; ['part three']);
  my $body  = Mail::Message::Body::Multipart-&gt;new(
    boundary =&gt; time . '--it-s-mine',
    preamble =&gt; &quot;This is a multi-part message in MIME format.\n\n&quot;,
    parts    =&gt; [ $intro, $folder-&gt;message(3)-&gt;decoded, $pgp ],
  );
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>charsetDetectAlgorithm</b>( [CODE|undef|METHOD] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Body::Encode</dd>
</dl> <h3>Constructing a body</h3>
<p>Extends &quot;Constructing a body&quot; in Mail::Message::Body.</p>
<dl> 
<dt>$obj-&gt;<b>attach</b>($messages|$bodies)</dt> 
<dd>Attach a list of $messages to this multipart. A new body is returned. When you specify $bodies, they will first be translated into real messages. MIME::Entity and Mail::Internet objects may be specified too. In any case, the parts will be coerced into Mail::Message::Part's. Improves base, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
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
<dt>$obj-&gt;<b>foreachComponent</b>(CODE)</dt> 
<dd>Execute the &quot;CODE&quot; for each component of the message: the preamble, the epilogue, and each of the parts. <p>Each component is a body and is passed as second argument to the &quot;CODE&quot;. The first argument is a reference to this multi-parted body. The &quot;CODE&quot; returns a body object. When any of the returned bodies differs from the body which was passed, then a new multi-part body will be returned. Reference to the not-changed bodies and the changed bodies will be included in that new multi-part.</p> <p>» example:</p>  <pre>  my $checked = $multi-&gt;foreachComponent(sub {$_[1]-&gt;check});
    </pre> </dd> 
<dt>$obj-&gt;<b>foreachLine</b>((CODE))</dt> 
<dd>It is NOT possible to call some code for each line of a multipart, because that would not only inflict damage to the body of each message part, but also to the headers and the part separators. Improves base, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>stripSignature</b>(%options)</dt> 
<dd>Removes all parts which contains data usually defined as being signature. The MIME::Type module provides this knowledge. A new multipart is returned, containing the remaining parts. No %options are defined yet, although some may be specified, because this method overrules the &quot;stripSignature&quot; method for normal bodies. Improves base, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct  <pre> -Option     --Defined in                    --Default
  max_lines    Mail::Message::Body::Construct  10
  pattern      Mail::Message::Body::Construct  qr/^--\s?$/
  result_type  Mail::Message::Body::Construct  &lt;same as current&gt;
    </pre> </dd>
</dl> <dl> 
<dt>max_lines =&gt; INTEGER|undef</dt> 
 
<dt>pattern =&gt; REGEX|STRING|CODE</dt> 
 
<dt>result_type =&gt; CLASS</dt> 

</dl> 
<dl> 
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
<dt>$obj-&gt;<b>boundary</b>( [STRING] )</dt> 
<dd>Returns the boundary which is used to separate the parts in this body. If none was read from file, then one will be assigned. With &quot;STRING&quot; you explicitly set the boundary to be used.</dd> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>epilogue</b>()</dt> 
<dd>Returns the epilogue; the text after the last message part (after the last real attachment). The epilogue is stored in a BODY object, and its encoding is taken from the general multipart header.</dd> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Inherited, see &quot;Access to the payload&quot; in Mail::Message::Body</dd> 
<dt>$obj-&gt;<b>part</b>($index)</dt> 
<dd>Returns only the part with the specified $index. You may use a negative value here, which counts from the back in the list. Parts which are flagged to be deleted are included in the count. <p>» example:</p>  <pre>  $message-&gt;body-&gt;part(2)-&gt;print;
  $body-&gt;part(1)-&gt;delete;
    </pre> </dd> 
<dt>$obj-&gt;<b>parts</b>( [&lt;'ALL'|'ACTIVE'|'DELETED'|'RECURSE'|$filter&gt;] )</dt> 
<dd>Return all parts by default, or when &quot;ALL&quot; is specified. &quot;ACTIVE&quot; returns the parts which are not flagged for deletion, as opposite to &quot;DELETED&quot;. &quot;RECURSE&quot; descents into all nested multiparts to collect all parts. <p>You may also specify a code reference which is called for each nested part. The first argument will be the message part. When the code returns &quot;true&quot;, the part is incorporated in the return list.</p> <p>» example:</p>  <pre>  print &quot;Number of attachments: &quot;,
     scalar $message-&gt;body-&gt;parts('ACTIVE');
  foreach my $part ($message-&gt;body-&gt;parts) {
     print &quot;Type: &quot;, $part-&gt;get('Content-Type');
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>preamble</b>()</dt> 
<dd>Returns the preamble; the text before the first message part (before the first real attachment). The preamble is stored in a BODY object, and its encoding is taken from the multipart header.</dd> 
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
<dt>Error: You cannot use foreachLine on a multipart.</dt> 
<dd><b>foreachLine()</b> should be used on decoded message bodies only, because it would attempt to modify part-headers and separators as well, which is clearly not acceptable. Cast by foreachLine()</dd> 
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
<dt>Error: data not convertible to a message (type is $type)</dt> 
<dd>An object which is not coercable into a Mail::Message::Part object was passed to the initiation. Cast by new()</dd> 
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
<dt>Error: unknown criterium $what to select parts.</dt> 
<dd>Valid choices for part selections are &quot;ALL&quot;, &quot;ACTIVE&quot;, &quot;DELETED&quot;, &quot;RECURSE&quot; or a code reference. However, some other argument was passed. Cast by parts()</dd> 
<dt>Error: unknown line terminator '$eol'.</dt> 
<dd>Cast by eol()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
