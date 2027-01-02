---
title: "Mail::Message::Body::Encode(3)"
name: "mail-message-body-encode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body-encode/"
description: "Mail::Message::Body::Encode – organize general message encodings"
---

<p>Mail::Message::Body::Encode – organize general message encodings</p> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $decoded = $msg-&gt;decoded;
  my $encoded = $msg-&gt;encode(mime_type =&gt; 'image/gif',
      transfer_encoding =&gt; 'base64');
  my $body = $msg-&gt;body;
  my $decoded = $body-&gt;decoded;
  my $encoded = $body-&gt;encode(transfer_encoding =&gt; '7bit');</code></pre><h2>DESCRIPTION</h2>
<p>Manages the message's body encodings and decodings on request of the main program. This package adds functionality to the Mail::Message::Body class when the <b>decoded()</b> or <b>encode()</b> method is called.</p>
<p>Four types of encodings are handled (in the right order)</p>
<ul> <li>eol encoding <p>Various operating systems have different ideas about how to encode the line termination. UNIX uses a LF character, MacOS uses a CR, and Windows uses a CR/LF combination. Messages which are transported over Internet will always use the CRLF separator.</p> </li> <li>transfer encoding <p>Messages transmitted over Internet have to be plain ASCII. Complicated characters and binary files (like images and archives) must be encoded during transmission to an ASCII representation.</p> <p>The implementation of the required encoders and decoders is found in the Mail::Message::TransferEnc set of packages. The related manual page lists the transfer encodings which are supported.</p> </li> <li>mime-type translation <p>NOT IMPLEMENTED YET</p> </li> <li>charset conversion</li>
</ul> <h2>METHODS</h2> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>charsetDetectAlgorithm</b>( [CODE|undef|METHOD] )</dt> 
<dd>When a body object does not specify its character-set, but that detail is required, then it gets autodetected. The default algorithm is implemented in <b>charsetDetect()</b>. You may change this default algorithm, or pass option &quot;charset_detect&quot; for each call to <b>encode()</b>. <p>When you call this method with an explicit &quot;undef&quot;, you reset the default. (Without parameter) the current algorithm (&quot;CODE&quot; or method name) is returned.</p> </dd>
</dl> <h3>Constructing a body</h3>
<dl> 
<dt>$obj-&gt;<b>charsetDetect</b>(%options)</dt> 
<dd>This is tricky. It is hard to detect whether the body originates from the program, or from an external source. And what about a database database? are those octets or strings? Please read &quot;Autodetection of character-set&quot; in Mail::Message::Body.  <pre> -Option  --Default
  external  &lt;C&lt;false&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>external =&gt; BOOLEAN</dt> 
<dd>Do only consider externally valid character-sets, implicitly: &quot;PERL&quot; is not an acceptable answer.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>check</b>()</dt> 
<dd>Check the content of the body not to include illegal characters. Which characters are considered illegal depends on the encoding of this body. <p>A body is returned which is checked. This may be the body where this method is called upon, but also a new object, when serious changes had to be made. If the check could not be made, because the decoder is not defined, then &quot;undef&quot; is returned.</p> </dd> 
<dt>$obj-&gt;<b>encode</b>(%options)</dt> 
<dd>Encode (translate) a Mail::Message::Body into a different format. See the DESCRIPTION above. Options which are not specified will not trigger conversions.  <pre> -Option           --Default
  charset            PERL
  charset_detect     &lt;built-in&gt;
  mime_type          undef
  result_type        &lt;same as source&gt;
  transfer_encoding  undef
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; CHARSET|'PERL'</dt> 
<dd>Only applies when the mime_type is textual. <p>If the CHARSET is explicitly specified (for instance &quot;iso-8859-10&quot;, then the data is being interpreted as raw bytes (blob), not as text. However, in case of &quot;PERL&quot;, it is considered to be an internal representation of characters (either latin1 or Perl's utf8 --not the same as utf-8--, you should not want to know).</p> <p>This setting overrules the charset attribute in the mime_type FIELD.</p> </dd> 
<dt>charset_detect =&gt; CODE</dt> 
<dd>When the body does not contain an explicit charset specification, then the RFC says it is &quot;us-ascii&quot;. In reality, this is not &quot;true&quot;: it is just an unknown character set. This often happens when text files are included as attachment, for instance a footer attachment. <p>When you want to be smarter than the default charset detector, you can provide your own function for this parameter. The function will get the transfer-decoded version of this body. You can change the default globally via <b>charsetDetectAlgorithm()</b>.</p> </dd> 
<dt>mime_type =&gt; STRING|FIELD</dt> 
<dd>Convert into the specified mime type, which can be specified as STRING or FIELD. The FIELD is a Mail::Message::Field-object, representing a &quot;Content-Type&quot; mime header. The STRING must be valid content for such header, and will be converted into a FIELD object. <p>The FIELD may contain attributes. Usually, it has a &quot;charset&quot; attribute, which explains the CHARSET of the content after content transfer decoding. The &quot;charset&quot; option will update/add this attribute. Otherwise (hopefully in rare cases) the CHARSET will be auto-detected when the body gets decoded.</p> </dd> 
<dt>result_type =&gt; CLASS</dt> 
<dd>The type of body to be created when the body is changed to fulfill the request on re-coding. Also the intermediate stages in the translation process (if needed) will use this type. CLASS must extend Mail::Message::Body.</dd> 
<dt>transfer_encoding =&gt; STRING|FIELD</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>encoded</b>(%options)</dt> 
<dd>Encode the body to a format what is acceptable to transmit or write to a folder file. This returns the body where this method was called upon when everything was already prepared, or a new encoded body otherwise. In either case, the body is checked.  <pre> -Option        --Default
  charset_detect  &lt;the default&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset_detect =&gt; CODE</dt> 
<dd>See <b>charsetDetectAlgorithm()</b>.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>eol</b>( ['CR'|'LF'|'CRLF'|'NATIVE'] )</dt> 
<dd>Returns the character (or characters) which are used to separate lines within this body. When a kind of separator is specified, the body is translated to contain the specified line endings. <p>» example:</p>  <pre>  my $body = $msg-&gt;decoded-&gt;eol('NATIVE');
  my $char = $msg-&gt;decoded-&gt;eol;
    </pre> </dd> 
<dt>$obj-&gt;<b>unify</b>($body)</dt> 
<dd>Unify the type of the given $body objects with the type of the called body. &quot;undef&quot; is returned when unification is impossible. If the bodies have the same settings, the $body object is returned unchanged. <p>Examples:</p>  <pre>  my $bodytype = Mail::Message::Body::Lines;
  my $html  = $bodytype-&gt;new(mime_type=&gt;'text/html', data =&gt; []);
  my $plain = $bodytype-&gt;new(mime_type=&gt;'text/plain', ...);
  my $unified = $html-&gt;unify($plain);
  # $unified is the data of plain translated to html (if possible).
    </pre> </dd>
</dl> <h3>About the payload</h3>
<dl> 
<dt>$obj-&gt;<b>dispositionFilename</b>( [$directory] )</dt> 
<dd>Various fields are searched for &quot;filename&quot; and &quot;name&quot; attributes. Without $directory, the name found will be returned unmodified. <p>When a $directory is given, a filename is composed. For security reasons, only the basename of the found name gets used and many potentially dangerous characters removed. If no name was found, or when the found name is already in use, then an unique name is generated.</p> <p>Don't forget to read RFC6266 section 4.3 for the security aspects in your email application.</p> </dd> 
<dt>$obj-&gt;<b>isBinary</b>()</dt> 
<dd>Returns &quot;true&quot; when the un-encoded message is binary data. This information is retrieved from knowledge provided by MIME::Types.</dd> 
<dt>$obj-&gt;<b>isText</b>()</dt> 
<dd>Returns &quot;true&quot; when the un-encoded message contains printable text.</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$any-&gt;<b>addTransferEncHandler</b>( $name, &lt;$class|$object&gt; )</dt> 
<dd>Relate the NAMEd transfer encoding to an OBJECTs or object of the specified $class. In the latter case, an object of that $class will be created on the moment that one is needed to do encoding or decoding. <p>The $class or $object must extend Mail::Message::TransferEnc. It will replace existing class and object for this $name.</p> <p>Why aren't you contributing this class to MailBox?</p> </dd> 
<dt>$obj-&gt;<b>getTransferEncHandler</b>($type)</dt> 
<dd>Get the transfer encoder/decoder which is able to handle $type, or return &quot;undef&quot; if there is no such handler.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Content-Transfer-Encoding '$te' requires explicit charset, defaulted to utf-8.</dt> 
<dd>Cast by encode()</dd> 
<dt>Warning: charset '$name' is not known.</dt> 
<dd>The encoding or decoding of a message body encounters a character set which is not understood by Perl's Encode module. Cast by encode()</dd> 
<dt>Warning: no decoder defined for transfer encoding '$encoding'.</dt> 
<dd>The data (message body) is encoded in a way which is not currently understood, therefore no decoding (or recoding) can take place. Cast by encode()</dd> 
<dt>Warning: no encoder defined for transfer encoding '$encoding'.</dt> 
<dd>The data (message body) has been decoded, but the required encoding is unknown. The decoded data is returned. Cast by encode()</dd> 
<dt>Error: unknown line terminator '$eol'.</dt> 
<dd>Cast by eol()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
