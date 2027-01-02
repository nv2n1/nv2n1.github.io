---
title: "Mail::Message::Body(3)"
name: "mail-message-body"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-body/"
description: "Mail::Message::Body – the data of a body in a message"
---

<p>Mail::Message::Body – the data of a body in a message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Body has extra code in
   Mail::Message::Body::Construct
   Mail::Message::Body::Encode
 Mail::Message::Body
   is a Mail::Reporter
 Mail::Message::Body
   is a Mail::Reporter
 Mail::Message::Body is extended by
   Mail::Message::Body::File
   Mail::Message::Body::Lines
   Mail::Message::Body::Multipart
   Mail::Message::Body::Nested
   Mail::Message::Body::String
 Mail::Message::Body is realized by
   Mail::Message::Body::Delayed
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my Mail::Message $msg = ...;
  my $body  = $msg-&gt;body;
  my @text  = $body-&gt;lines;
  my $text  = $body-&gt;string;
  my $file  = $body-&gt;file;  # IO::File
  $body-&gt;print(\*FILE);
  my $content_type = $body-&gt;type;
  my $transfer_encoding = $body-&gt;transferEncoding;
  my $encoded = $body-&gt;encode(mime_type =&gt; 'text/html',
     charset =&gt; 'us-ascii', transfer_encoding =&gt; 'none');\n";
  my $decoded = $body-&gt;decoded;</code></pre><h2>DESCRIPTION</h2>
<p>The encoding and decoding functionality of a Mail::Message::Body is implemented in the Mail::Message::Body::Encode package. That package is automatically loaded when encoding and decoding of messages needs to take place. Methods to simply build an process body objects are implemented in Mail::Message::Body::Construct.</p>
<p>The body of a message (a Mail::Message object) is stored in one of the many body types. The functionality of each body type is equivalent, but there are performance differences. Each body type has its own documentation with details about its implementation.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Returns the body as string --which will trigger completion-- unless called to produce a string for &quot;Carp&quot;. The latter to avoid deep recursions. <p>» example: stringification of body</p>  <pre>  print $msg-&gt;body;   # implicit by print
  my $body = $msg-&gt;body;
  my $x    = &quot;$body&quot;; # explicit by interpolation
    </pre> </dd> 
<dt>overload: <b>'=='</b> numerical comparison</dt> 
<dd>compares if two references point to the same message. This only produces correct results is both arguments are message references <b>within the same folder</b>. <p>» example: use of numeric comparison on a body</p>  <pre>  my $skip = $folder-&gt;message(3);
  foreach my $msg (@$folder)
  {   next if $msg == $skip;
      $msg-&gt;send;
  }
    </pre> </dd> 
<dt>overload: <b>'@{}'</b> addressed as array</dt> 
<dd>When a body object is used as being an array reference, the lines of the body are returned. This is the same as using <b>lines()</b>. <p>» example: using a body as array</p>  <pre>  print $body-&gt;lines-&gt;[1];  # second line
  print $body-&gt;[1];         # same
  my @lines = $body-&gt;lines;
  my @lines = @$body;       # same
    </pre> </dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>Always returns a &quot;true&quot; value, which is needed to have overloaded objects to be used as in if($body). Otherwise, &quot;if(defined $body)&quot; would be needed to avoid a runtime error.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Return a copy of this body, usually to be included in a cloned message. Use <b>Mail::Message::clone()</b> for a whole message.</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>BE WARNED that, what you specify here are encodings and such which are already in place. The options will not trigger conversions. When you need conversions, first create a body with options which tell what you've got, and then call <b>encode()</b> for what you need. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option           --Default
  based_on           undef
  charset            'PERL'
  checked            false
  content_id         undef
  data               undef
  description        undef
  disposition        undef
  eol                'NATIVE'
  file               undef
  filename           undef
  language           undef
  message            undef
  mime_type          'text/plain'
  modified           false
  transfer_encoding  'none'
    </pre> </dd>
</dl> <dl> 
<dt>based_on =&gt; $body</dt> 
<dd>The information about encodings must be taken from the specified $body, unless specified differently.</dd> 
<dt>charset =&gt; $charset|'PERL'|&lt;undef&gt;</dt> 
<dd>Defines the character-set which is used in the data. Only useful in combination with a &quot;mime_type&quot; which refers to &quot;text&quot; in any shape, which does not contain an explicit charset already. This field is case-insensitive. <p>When a known CHARSET is provided and the mime-type says &quot;text&quot;, then the data is expected to be raw octets in that particular encoding (see Encode). When 'PERL' is given, then then the data is in Perl's internal encoding; either cp1252 or utf8. More details in &quot;Character encoding PERL&quot;</p> </dd> 
<dt>checked =&gt; BOOLEAN</dt> 
<dd>Whether the added information has been check not to contain illegal octets with respect to the transfer encoding and mime type. If not checked, and then set as body for a message, it will be.</dd> 
<dt>content_id =&gt; STRING</dt> 
<dd>In &quot;multipart/related&quot; MIME content, the &quot;content_id&quot; is required to allow access to the related content via a &quot;cid:&lt;...&gt;&quot; descriptor of an inline disposition. <p>A &quot;Content-ID&quot; is supposed to be globally unique. As such, it is common to append &quot;@computer.domain&quot; to the end of some unique string. As other content in the &quot;multipart/related&quot; container also needs to know what this &quot;Content-ID&quot; is, this should be left to the imagination of the person making the content (for now).</p> <p>As a MIME header field, the &quot;Content-ID&quot; string is expected to be inside angle brackets</p> </dd> 
<dt>data =&gt; \@lines|$text</dt> 
<dd>The content of the body. The only way to set the content of a body is during the creation of the body. So if you want to modify the content of a message, you need to create a new body with the new content and add that to the body. The reason behind this, is that correct encodings and body information must be guaranteed. It avoids your hassle in calculating the number of lines in the body, and checking whether bad characters are enclosed in text. <p>Specify @lines each terminated by a newline, or one $text which may contain multiple lines, separated and terminated by a newline.</p> </dd> 
<dt>description =&gt; STRING|$field</dt> 
<dd>Informal information about the body content. The data relates to the &quot;Content-Description&quot; field. Specify a STRING which will become the field content, or a real $field object.</dd> 
<dt>disposition =&gt; STRING|$field</dt> 
<dd>How this message can be decomposed. The data relates to the &quot;Content-Disposition&quot; field. Specify a STRING which will become the field content, or a real $field. <p>The content of this field is specified in RFC 1806. The body of the field can be &quot;inline&quot;, to indicate that the body is intended to be displayed automatically upon display of the message. Use &quot;attachment&quot; to indicate that they are separate from the main body of the mail message, and that their display should not be automatic, but contingent upon some further action of the user.</p> <p>The &quot;filename&quot; attribute specifies a name to which is suggested to the reader of the message when it is extracted.</p> <p>RFC9078 adds type &quot;reaction&quot;. This part content is restricted to a single line of emoji's. For this kind, you need to pass the $field here, as well as mime-type &quot;text/plain&quot;.</p> </dd> 
<dt>eol =&gt; 'CR'|'LF'|'CRLF'|'NATIVE'</dt> 
<dd>Convert the message into having the specified string as line terminator for all lines in the body. &quot;NATIVE&quot; is used to represent the &quot;\n&quot; on the current platform and will be translated in the applicable one. <p>BE WARNED that folders with a non-native encoding may appear on your platform, for instance in Windows folders handled from a UNIX system. The eol encoding has effect on the size of the body!</p> </dd> 
<dt>file =&gt; $file|$handle|$io</dt> 
<dd>Read the data from the specified $file name, file $handle, or object of type &quot;IO::Handle&quot;.</dd> 
<dt>filename =&gt; $file</dt> 
<dd>Overrule/set $file name for content-disposition.</dd> 
<dt>language =&gt; STRING|\@lang|$field</dt> 
<dd>RFC3282 &quot;Content-Language&quot; field, containing a comma separated list of language codes.</dd> 
<dt>message =&gt; $message</dt> 
<dd>The $message where this body belongs to.</dd> 
<dt>mime_type =&gt; STRING|$field|$mime</dt> 
<dd>The type of data which is added. You may specify a content of a header line as STRING, or a $field object. You may also specify a MIME::Type object. In any case, it will be kept internally as a real field (a Mail::Message::Field object). This relates to the &quot;Content-Type&quot; header field. <p>A mime-type specification consists of two parts: a general class (&quot;text&quot;, &quot;image&quot;, &quot;application&quot;, etc) and a specific sub-class. Examples for specific classes with &quot;text&quot; are &quot;plain&quot;, &quot;html&quot;, and &quot;xml&quot;. This field is case-insensitive but case preserving. The default mime-type is &quot;text/plain&quot;,</p> </dd> 
<dt>modified =&gt; BOOLEAN</dt> 
<dd>Whether the body is flagged modified, directly from its creation.</dd> 
<dt>transfer_encoding =&gt; STRING|$field</dt> 
<dd>The encoding that the data has. If the data is to be encoded, than you will have to call <b>encode()</b> after the body is created. That will return a new encoded body. This $field is case-insensitive and relates to the &quot;Content-Transfer-Encoding&quot; field in the header.</dd>
</dl> <p>» example:</p>

<pre>  my $body = Mail::Message::Body::String-&gt;new(file =&gt; \*IN,
     mime_type =&gt; 'text/html; charset=&quot;ISO-8859-1&quot;');
  my $body = Mail::Message::Body::Lines-&gt;new(data =&gt; [&quot;first\n&quot;, $second],
     charset =&gt; 'ISO-10646', transfer_encoding =&gt; 'none');
  my $body = Mail::Message::Body::Lines-&gt;new(data =&gt; \@lines,
     transfer_encoding =&gt; 'base64');
  my $body = Mail::Message::Body::Lines-&gt;new(file =&gt; 'picture.gif',
     mime_type =&gt; 'image/gif', content_id =&gt; '&lt;12345@example.com&gt;',
     disposition =&gt; 'inline');
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>charsetDetectAlgorithm</b>( [CODE|undef|METHOD] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Body::Encode</dd>
</dl> <h3>Constructing a body</h3>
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
<dd>Returns a body, an object which is (a sub-)class of a Mail::Message::Body, which contains a simplified representation of textual data. The returned object may be the object where this is called on, but may also be a new body of any type.  <pre>  my $dec = $body-&gt;decoded;
    </pre> <p>is equivalent with</p>  <pre>  my $dec = $body-&gt;encode(
    mime_type         =&gt; 'text/plain',
    transfer_encoding =&gt; 'none',
    charset           =&gt; 'PERL',
  );
    </pre> <p>The $dec which is returned is a body. Ask with the <b>mimeType()</b> method what is produced. This $dec body is <b>not related to a header</b>.</p>  <pre> -Option     --Default
  result_type  &lt;same as current&gt;
    </pre> </dd>
</dl> <dl> 
<dt>result_type =&gt; CLASS</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>encode</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>encoded</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>eol</b>( ['CR'|'LF'|'CRLF'|'NATIVE'] )</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>foreachLine</b>(CODE)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>stripSignature</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Construct</dd> 
<dt>$obj-&gt;<b>unify</b>($body)</dt> 
<dd>Inherited, see &quot;Constructing a body&quot; in Mail::Message::Body::Encode</dd>
</dl> <h3>The body</h3>
<dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Returns a &quot;true&quot; or &quot;false&quot; value, depending on whether the body of this message has been read from file. This can only &quot;false&quot; for a Mail::Message::Body::Delayed.</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Returns whether this message-body contains parts which are messages by themselves.</dd> 
<dt>$obj-&gt;<b>isNested</b>()</dt> 
<dd>Only &quot;true&quot; for a message body which contains exactly one sub-message: the &quot;Mail::Message::Body::Nested&quot; body type.</dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Returns the message (or message part) where this body belongs to, optionally setting it to a new $message first. If &quot;undef&quot; is passed, the body will be disconnected from the message.</dd> 
<dt>$obj-&gt;<b>partNumberOf</b>($part)</dt> 
<dd>Returns a string for multiparts and nested, otherwise an error. It is used in <b>Mail::Message::partNumber()</b>.</dd>
</dl> <h3>About the payload</h3>
<dl> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the character set which is used in the text body as string. This is part of the result of what the &quot;type&quot; method returns.</dd> 
<dt>$obj-&gt;<b>checked</b>( [BOOLEAN] )</dt> 
<dd>Returns whether the body encoding has been checked or not (optionally after setting the flag to a new value).</dd> 
<dt>$obj-&gt;<b>contentId</b>( [STRING|$field] )</dt> 
<dd>Returns (optionally after setting) the id (unique reference) of a message part. The related header field is &quot;Content-ID&quot;. A Mail::Message::Field object is returned (which stringifies into the field content). The field content will be &quot;none&quot; if no disposition was specified. <p>The argument can be a &quot;STRING&quot; (which is converted into a field), or a fully prepared header $field.</p> </dd> 
<dt>$obj-&gt;<b>description</b>( [STRING|$field] )</dt> 
<dd>Returns (optionally after setting) the informal description of the body content. The related header field is &quot;Content-Description&quot;. A Mail::Message::Field object is returned (which stringifies into the field content). The field content will be &quot;none&quot; if no disposition was specified. <p>The argument can be a &quot;STRING&quot; (which is converted into a field), or a fully prepared header field.</p> </dd> 
<dt>$obj-&gt;<b>disposition</b>( [STRING|$field] )</dt> 
<dd>Returns (optionally after setting) how the message can be disposed (unpacked). The related header field is &quot;Content-Disposition&quot;. A Mail::Message::Field object is returned (which stringifies into the field content). The field content will be &quot;none&quot; if no disposition was specified. <p>The argument can be a &quot;STRING&quot; (which is converted into a field), or a fully prepared header field.</p> <p>RFC9078 adds type &quot;reaction&quot;. This part content is restricted to a single line of emoji's.</p> </dd> 
<dt>$obj-&gt;<b>dispositionFilename</b>( [$directory] )</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isBinary</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isText</b>()</dt> 
<dd>Inherited, see &quot;About the payload&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>language</b>( [@langs|\@langs|$langs|$field] )</dt> 
<dd>Returns (optionally after setting) the &quot;Content-Language&quot; header, as specified in RFC3282. Returns the field with a comma separated list of languages as body.</dd> 
<dt>$obj-&gt;<b>mimeType</b>()</dt> 
<dd>Returns a MIME::Type object which is related to this body's type. This differs from the &quot;type&quot; method, which results in a Mail::Message::Field. <p>» example:</p>  <pre>  if($body-&gt;mimeType eq 'text/html') {...}
  print $body-&gt;mimeType-&gt;simplified;
    </pre> </dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Returns the number of lines in the message body. For multi-part messages, this includes the header lines and boundaries of all the parts.</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>The total number of bytes in the message body. The size of the body is computed in the shape it is in. For example, if this is a base64 encoded message, the size of the encoded data is returned; you may want to call <b>Mail::Message::decoded()</b> first.</dd> 
<dt>$obj-&gt;<b>transferEncoding</b>( [STRING|$field] )</dt> 
<dd>Returns the transfer-encoding of the data within this body as Mail::Message::Field (which stringifies to its content). If it needs to be changed, call the <b>encode()</b> or <b>encoded()</b> method. When no encoding is present, the field contains the text &quot;none&quot;. <p>The optional &quot;STRING&quot; or $field enforces a new encoding to be set, without the actual required translations.</p> <p>» example:</p>  <pre>  my $transfer = $msg-&gt;decoded-&gt;transferEncoding;
  $transfer-&gt;print;   # --&gt; Content-Encoding: base64
  print $transfer;    # --&gt; base64
  if($msg-&gt;body-&gt;transferEncoding eq 'none') {...}
    </pre> </dd> 
<dt>$obj-&gt;<b>type</b>( [STRING|$field] )</dt> 
<dd>Returns the type of information the body contains as Mail::Message::Field object. The type is taken from the header field &quot;Content-Type&quot;. If the header did not contain that field, then you will get a default field containing &quot;text/plain&quot;. <p>You usually can better use <b>mimeType()</b>, because that will return a clever object with type information.</p> <p>» example:</p>  <pre>  my $msg     = $folder-&gt;message(6);
  $msg-&gt;get('Content-Type')-&gt;print;
     # --&gt; Content-Type: text/plain; charset=&quot;us-ascii&quot;
  my $content = $msg-&gt;decoded;
  my $type    = $content-&gt;type;
  print &quot;This is a $type message\n&quot;;
     # --&gt; This is a text/plain; charset=&quot;us-ascii&quot; message
  print &quot;This is a &quot;, $type-&gt;body, &quot;message\n&quot;;
     # --&gt; This is a text/plain message
  print &quot;Comment: &quot;, $type-&gt;comment, &quot;\n&quot;;
     # --&gt; Comment: charset=&quot;us-ascii&quot;
    </pre> </dd>
</dl> <h3>Access to the payload</h3>
<dl> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Returns whether the last line of the body is terminated by a new-line (in transport it will become a CRLF). An empty body will return &quot;true&quot; as well: the newline comes from the line before it.</dd> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Return the content of the body as a file handle. The returned stream may be a real file, or a simulated file in any form that Perl supports. While you may not be able to write to the file handle, you can read from it. <p>WARNING: Even if the file handle supports writing, do not write to the file handle. If you do, some of the internal values of the Mail::Message::Body may not be updated.</p> </dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Return the content of the body as a list of lines (in LIST context) or a reference to an array of lines (in SCALAR context). In scalar context the array of lines is cached to avoid needless copying and therefore provide much faster access for large messages. <p>To just get the number of lines in the body, use the <b>nrLines()</b> method, which is usually much more efficient.</p> <p>BE WARNED: For some types of bodies the reference will refer to the original data. You must not change the referenced data! If you do, some of the essential internal variables of the Mail::Message::Body may not be updated.</p> <p>» example:</p>  <pre>  my @lines    = $body-&gt;lines;     # copies lines
  my $line3    = ($body-&gt;lines)[3] # only one copy
  print $lines[0];
  my $linesref = $body-&gt;lines;     # reference to originals
  my $line3    = $body-&gt;lines-&gt;[3] # only one copy (faster)
  print $linesref-&gt;[0];
  print $body-&gt;[0];                # by overloading
    </pre> </dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the body to the specified $fh (defaults to the selected handle). an IO::File object or... any object with a print() method will do. Nothing useful is returned.</dd> 
<dt>$obj-&gt;<b>printEscapedFrom</b>($fh)</dt> 
<dd>Print the body to the specified $fh but all lines which start with 'From ' (optionally already preceded by &gt;'s) will habe an &gt; added in front. Nothing useful is returned.</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Return the content of the body as a scalar (a single string). This is a copy of the internally kept information. <p>» example:</p>  <pre>  my $text = $body-&gt;string;
  print &quot;Body: $body\n&quot;;     # by overloading
    </pre> </dd> 
<dt>$obj-&gt;<b>stripTrailingNewline</b>()</dt> 
<dd>Remove the newline from the last line, or the last line if it does not contain anything else than a newline.</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Write the content of the body to a file. Be warned that you may want to decode the body before writing it!  <pre> -Option  --Default
  filename  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>filename =&gt; FILENAME</dt> 

</dl> <p>» example: write the data to a file</p>

<pre>  use File::Temp;
  my $fn = tempfile;
  $message-&gt;decoded-&gt;write(filename =&gt; $fn);
</pre>
<p>» example: using the content-disposition information to write</p>

<pre>  use File::Temp;
  my $dir = tempdir; mkdir $dir or die;
  my $fn  = $message-&gt;body-&gt;dispositionFilename($dir);
  $message-&gt;decoded-&gt;write(filename =&gt; $fn);
</pre> <h3>Internals</h3>
<dl> 
<dt>$any-&gt;<b>addTransferEncHandler</b>( $name, &lt;$class|$object&gt; )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>contentInfoFrom</b>($head)</dt> 
<dd>Transfer the body related info from the header into this body.</dd> 
<dt>$obj-&gt;<b>contentInfoTo</b>($head)</dt> 
<dd>Copy the content information (the &quot;Content-*&quot; fields) into the specified $head. The body was created from raw data without the required information, which must be added. See also <b>contentInfoFrom()</b>.</dd> 
<dt>$obj-&gt;<b>fileLocation</b>( [$begin, $end] )</dt> 
<dd>The location of the body in the file. Returned a list containing begin and end. The begin is the offsets of the first byte if the folder used for this body. The end is the offset of the first byte of the next message.</dd> 
<dt>$obj-&gt;<b>getTransferEncHandler</b>($type)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Body::Encode</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Returns whether the body has changed.</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Be sure that the body is loaded. This returns the loaded body.</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Change the body modification flag. This will force a re-write of the body to a folder file when it is closed. It is quite dangerous to change the body: the same body may be shared between messages within your program. <p>Especially be warned that you have to change the message-id when you change the body of the message: no two messages should have the same id.</p> <p>Without value, the current setting is returned, although you can better use <b>isModified()</b>.</p> </dd> 
<dt>$obj-&gt;<b>moveLocation</b>( [$distance] )</dt> 
<dd>Move the registration of the message to a new location over $distance. This is called when the message is written to a new version of the same folder-file.</dd> 
<dt>$obj-&gt;<b>read</b>( $parser, $head, $bodytype, [$chars, [$lines]] )</dt> 
<dd>Read the body with the $parser from file. The implementation of this method will differ between types of bodies. The $bodytype argument is a class name or a code reference of a routine which can produce a class name, and is used in multipart bodies to determine the type of the body for each part. <p>The $chars argument is the estimated number of bytes in the body, or &quot;undef&quot; when this is not known. This data can sometimes be derived from the header (the &quot;Content-Length&quot; line) or file-size.</p> <p>The second argument is the estimated number of $lines of the body. It is less useful than the $chars but may be of help determining whether the message separator is trustworthy. This value may be found in the &quot;Lines&quot; field of the header.</p> </dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>When an unknown method is called on a message body object, this may not be problematic. For performance reasons, some methods are implemented in separate files, and only demand-loaded. If this delayed compilation of additional modules does not help, an error will be produced. Improves base, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2> <h3>Access to the body</h3>
<p>A body can be contained in a message, but may also live without a message. In both cases it stores data, and the same questions can be asked: what type of data it is, how many bytes and lines, what encoding is used. Any body can be encoded and decoded, returning a new body object. However, bodies which are part of a message will always be in a shape that they can be written to a file or send to somewhere: they will be encoded if needed.</p>
<p>» Example</p>

<pre>  my $body    = Mail::Message::Body::String-&gt;new(mime_type =&gt; 'image/gif');
  $body-&gt;print(\*OUT);    # this is binary image data...
  my $encoded = $message-&gt;body($body);
  $encoded-&gt;print(\*OUT); # ascii data, encoded image
</pre>
<p>Now encoded refers to the body of the $message which is the content of $body in a shape that it can be transmitted. Usually &quot;base64&quot; encoding is used.</p> <h3>Body class implementation</h3>
<p>The body of a message can be stored in many ways. Roughly, the implementations can be split in two groups: the data collectors and the complex bodies. The primer implement various ways to access data, and are full compatible: they only differ in performance and memory footprint under different circumstances. The latter are created to handle complex multiparts and lazy extraction.</p>
<p><i>Data collector bodies</i></p>
<ul> <li>Mail::Message::Body::String <p>The whole message body is stored in one scalar. Small messages can be contained this way without performance penalties.</p> </li> <li>Mail::Message::Body::Lines <p>Each line of the message body is stored as single scalar. This is a useful representation for a detailed look in the message body, which is usually line-organized.</p> </li> <li>Mail::Message::Body::File <p>The message body is stored in an external temporary file. This type of storage is especially useful when the body is large, the total folder is large, or memory is limited.</p> </li> <li>&quot;Mail::Message::Body::InFolder&quot; <p>NOT IMPLEMENTED YET. The message is kept in the folder, and is only taken out when the content is changed.</p> </li> <li>&quot;Mail::Message::Body::External&quot; <p>NOT IMPLEMENTED YET. The message is kept in a separate file, usually because the message body is large. The difference with the &quot;::External&quot; object is that this external storage stays this way between closing and opening of a folder. The &quot;::External&quot; object only uses a file when the folder is open.</p> </li>
</ul>
<p><i>Complex bodies</i></p>
<ul> <li>Mail::Message::Body::Delayed <p>The message-body is not yet read, but the exact location of the body is known so the message can be read when needed. This is part of the lazy extraction mechanism. Once extracted, the object can become any simple or complex body.</p> </li> <li>Mail::Message::Body::Multipart <p>The message body contains a set of sub-messages (which can contain multipart bodies themselves). Each sub-message is an instance of Mail::Message::Part, which is an extension of Mail::Message.</p> </li> <li>Mail::Message::Body::Nested <p>Nested messages, like &quot;message/rfc822&quot;: they contain a message in the body. For most code, they simply behave like multiparts.</p> </li>
</ul> <h3>Character encoding PERL</h3>
<p>A body object can be part of a message, or stand-alone. In case it is a part of a message, the &quot;transport encoding&quot; and the content must be in a shape that the data can be transported via SMTP.</p>
<p>However, when you want to process the body data in simple Perl (or when you construct the body data from normal Perl strings), you need to be aware of Perl's internal representation of strings. That can either be cp1252 (extended latin1) or utf8 (not real UTF-8, but something alike, see the perlunicode manual page) So, before you start using the data from an incoming message, do</p>

<pre>  my $body  = $msg-&gt;decoded;
  my @lines = $body-&gt;lines;
</pre>
<p>Now, the body has character-set 'PERL' (when it is text)</p>
<p>When you create a new body which contains text content (the default), it will be created with character-set 'PERL' unless you specify a character-set explicitly.</p>

<pre>  my $body = Mail::Box::Body::Lines-&gt;new(data =&gt; \@lines);
  # now mime=text/plain, charset=PERL
  my $msg  = Mail::Message-&gt;buildFromBody($body);
  $msg-&gt;body($body);
  $msg-&gt;attach($body);   # etc
  # these all will convert the charset=PERL into real utf-8,
  # cp1252 or us-ascii, which depends on the characters found.
</pre>
<p><i>Autodetection of character-set</i></p>
<p>This &quot;Body&quot; object represents data as part of an existing message, or to become part of a message. The body can be in two states:</p>
<dl> 
<dt>1. ready to be processed textually, using Perl's string operations</dt> 
 
<dt>2. raw bytes read or to be written</dt> 

</dl>
<p>In the first case, the body content has no transfer encoding on it (&quot;none&quot;), and the character-set is &quot;PERL&quot;. In the second version, the body may have transfer encoding and has an (IANA listed) charset on it (defaults to &quot;us-ascii&quot;)</p>
<p>Using <b>encode()</b> (maybe via <b>decoded()</b>), you can convert bodies from one state into a different one. In one go, you can change the transfer-encoding, the character-set, or whether it is in PERL string format or raw (in bytes).</p>
<p>A serious problem is created when a conversion is needed, while the input or output character-set is not explicitly known. The email RFCs state that the default is &quot;us-ascii&quot;. However, in the real world it can be anything. Therefore, in such situations autodetection kicks in.</p>
<dl> 
<dt>1.</dt> 
<dd>When a Body is read (using <b>Mail::Message::read()</b> and friends), the character-set may stay undefined until transfer-decoding has been applicied. At that moment, (configurable auto-detection) is applied;</dd> 
<dt>2.</dt> 
<dd>When a Body is created witin the program, without specific character-set, it will use 'PERL';</dd> 
<dt>3.</dt> 
<dd>When a Body is written, the requested character-set is not specified, and the current character-set is &quot;PERL&quot;, then auto-dectection is used. This may result in &quot;us-ascii&quot;, &quot;cp1252&quot; and &quot;utf-8&quot;;</dd> 
<dt>4.</dt> 
<dd>In all other cases, the character-set is known so &quot;easy&quot;.</dd>
</dl> <h2>DIAGNOSTICS</h2>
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
<dt>Fault: error closing $file after write body: $!</dt> 
<dd>Cast by write()</dd> 
<dt>Error: message body: illegal datatype '$type' for data option.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: message body: illegal datatype '$type' for file option.</dt> 
<dd>Cast by new()</dd> 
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
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
