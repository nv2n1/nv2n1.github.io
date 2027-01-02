---
title: "Mail::Message::Replace::MailInternet(3)"
name: "mail-message-replace-mailinternet"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-replace-mailinternet/"
description: "Mail::Message::Replace::MailInternet – fake Mail::Internet"
---

<p>Mail::Message::Replace::MailInternet – fake Mail::Internet</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Replace::MailInternet
   is a Mail::Message
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # change
  use Mail::Internet;
  # into
  use Mail::Message::Replace::MailInternet;
  # in existing code, and the code should still work, but
  # with the Mail::Message features.</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper around a Mail::Message, which simulates a Mail::Internet object. The name-space of that module is hijacked and many methods are added.</p>
<p>Most methods will work without any change, but you may need to have a look at your <b>smtpsend()</b> and <b>send()</b> calls.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message.</p>  <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>dup</b>()</dt> 
<dd>Duplicate the message. The result will again be a Mail::Internet compatible object.</dd> 
<dt>$obj-&gt;<b>empty</b>()</dt> 
<dd>Remove all data from this object. Very dangerous!</dd> 
<dt>$class-&gt;<b>new</b>( [$arg], [%options] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Defined in     --Default
  Body                         undef
  FoldLength                   79
  Header                       undef
  MailFrom                     'KEEP'
  Modify                       false
  body        Mail::Message    undef
  body_type   Mail::Message    Mail::Message::Body::Lines
  deleted     Mail::Message    false
  field_type  Mail::Message    undef
  head        Mail::Message    undef
  head_type   Mail::Message    Mail::Message::Replace::MailHeader
  labels      Mail::Message    +{}
  messageId   Mail::Message    undef
  message_id  Mail::Message    undef
  modified    Mail::Message    false
  trusted     Mail::Message    false
    </pre> </dd>
</dl> <dl> 
<dt>Body =&gt; \@lines</dt> 
<dd>Array of &quot;\n&quot; terminated lines. If not specified, the lines will be read from $arg.</dd> 
<dt>FoldLength =&gt; $octets</dt> 
<dd>Number of characters (encoded $octets) permitted on any refolded header line. Passed to Mail::Message::Replace::MailHeader::new(FoldLength).</dd> 
<dt>Header =&gt; $head</dt> 
<dd>The Mail::Header object, which is passed here, is a fake one as well... It is translated into a new(head). If not given, the header will be parsed from the $arg.</dd> 
<dt>MailFrom =&gt; 'IGNORE'|'ERROR'|'COERCE'|'KEEP'</dt> 
<dd>What to do with leading &quot;&quot;From &quot;&quot; lines in e-mail data. Passed to Mail::Message::Replace::MailHeader::new(MailFrom).</dd> 
<dt>Modify =&gt; BOOLEAN</dt> 
<dd>Whether to re-fold all the incoming fields. Passed to Mail::Message::Replace::MailHeader::new(Modify).</dd> 
<dt>body =&gt; $object</dt> 
 
<dt>body_type =&gt; $class</dt> 
 
<dt>deleted =&gt; BOOLEAN</dt> 
 
<dt>field_type =&gt; $class</dt> 
 
<dt>head =&gt; $object</dt> 
 
<dt>head_type =&gt; $class</dt> 
 
<dt>labels =&gt; \@pairs|\%settings</dt> 
 
<dt>messageId =&gt; $id</dt> 
 
<dt>message_id =&gt; $id</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl> <p>» example: replace traditional Mail::Internet by this wrapper</p>

<pre>  # was
  use Mail::Internet;
  my $mi = Mail::Internet-&gt;new(@options);
  # becomes
  use Mail::Message::Replace::MailInternet;
  my $mi = Mail::Internet-&gt;new(@options);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>MailFrom</b>( [STRING] )</dt> 
<dd>Your email address.</dd> 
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
<dt>$obj-&gt;<b>add_signature</b>( [$filename] )</dt> 
<dd>Replaced by <b>sign()</b>, but still usable. $filename is the file which contains the signature, which defaults to &quot;$ENV{HOME}/.signature&quot;.</dd> 
<dt>$obj-&gt;<b>bounce</b>( [&lt;$rg_object|%options&gt;] )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Bounce</dd> 
<dt>$class-&gt;<b>build</b>( [$message|$part|$body], @fields, %options )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build</dd> 
<dt>$class-&gt;<b>buildFromBody</b>($body, [$head], $headers)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build</dd> 
<dt>$obj-&gt;<b>extract</b>(\@lines|$fh)</dt> 
<dd>Read header and body from an ARRAY or $fh</dd> 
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
<dt>$any-&gt;<b>read</b>(\@lines|$fh, %options)</dt> 
<dd>Read header and body from the specified ARRAY or $fh. When used as object method, <b>Mail::Message::read()</b> is called, to be MailBox compliant. As class method, the Mail::Internet compatible read is called. %options are only available in the first case. Improves base, see &quot;Constructing a message&quot; in Mail::Message::Construct::Read  <pre> -Option             --Defined in                    --Default
  body_type            Mail::Message::Construct::Read  undef
  parser_class         Mail::Message::Construct::Read  undef
  seekable             Mail::Message::Construct::Read  false
  strip_status_fields  Mail::Message::Construct::Read  true
  trusted              Mail::Message::Construct::Read  true
    </pre> </dd>
</dl> <dl> 
<dt>body_type =&gt; $type</dt> 
 
<dt>parser_class =&gt; $type</dt> 
 
<dt>seekable =&gt; BOOLEAN</dt> 
 
<dt>strip_status_fields =&gt; BOOLEAN</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>read_body</b>(\@lines|$fh)</dt> 
<dd>Read only the message's body from the ARRAY or $fh.</dd> 
<dt>$obj-&gt;<b>read_header</b>(\@lines|$fh)</dt> 
<dd>Read only the message's header from the ARRAY or $fh</dd> 
<dt>$obj-&gt;<b>rebuild</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Rebuild</dd> 
<dt>$obj-&gt;<b>reply</b>(%options)</dt> 
<dd>BE WARNED: the main job for creating a reply is done by <b>Mail::Message::reply()</b>, which may produce a result which is compatible, but may be different from Mail::Internet's version. Improves base, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply  <pre> -Option         --Defined in                     --Default
  Bcc              Mail::Message::Construct::Reply  undef
  Cc               Mail::Message::Construct::Reply  &lt;'cc' in current&gt;
  Exclude                                           []
  From             Mail::Message::Construct::Reply  &lt;'to' in current&gt;
  Inline                                            &gt;
  Keep                                              []
  Message-ID       Mail::Message::Construct::Reply  &lt;uniquely generated&gt;
  ReplyAll                                          &lt;C&lt;false&gt;&gt;
  Subject          Mail::Message::Construct::Reply  replySubject()
  To               Mail::Message::Construct::Reply  &lt;sender in current&gt;
  body             Mail::Message::Construct::Reply  undef
  group_reply      Mail::Message::Construct::Reply  true
  header_template                                   $ENV{HOME}/.mailhdr
  include          Mail::Message::Construct::Reply  'INLINE'
  max_signature    Mail::Message::Construct::Reply  10
  message_type     Mail::Message::Construct::Reply  Mail::Message
  postlude         Mail::Message::Construct::Reply  undef
  prelude          Mail::Message::Construct::Reply  undef
  quote            Mail::Message::Construct::Reply  '&gt; '
  signature        Mail::Message::Construct::Reply  undef
  strip_signature  Mail::Message::Construct::Reply  qr/^--\s/
    </pre> </dd>
</dl> <dl> 
<dt>Bcc =&gt; $body|$address|\@addresses</dt> 
 
<dt>Cc =&gt; $body|$address|\@addresses</dt> 
 
<dt>Exclude =&gt; \@names</dt> 
<dd>Remove the fields with the specified names from the produced reply message.</dd> 
<dt>From =&gt; $body|$address|\@addresses</dt> 
 
<dt>Inline =&gt; STRING</dt> 
<dd>Quotation STRING, which is translated into reply(quote). The normal default of &quot;quote&quot; is &quot;&gt; &quot;, in stead of &quot;&gt;&quot;.</dd> 
<dt>Keep =&gt; \@names</dt> 
<dd>Copy all header fields with the specified NAMES from the source to the reply message.</dd> 
<dt>Message-ID =&gt; $field|$line</dt> 
 
<dt>ReplyAll =&gt; BOOLEAN</dt> 
<dd>Reply to the group? Translated into reply(group_reply), which has as default the exact oposite of this option, being &quot;true&quot;.</dd> 
<dt>Subject =&gt; $field|$line|CODE</dt> 
 
<dt>To =&gt; $body|$address|\@addresses</dt> 
 
<dt>body =&gt; $body</dt> 
 
<dt>group_reply =&gt; BOOLEAN</dt> 
 
<dt>header_template =&gt; $filename|undef</dt> 
<dd>Read the return header from the template file. When this is explicitly set to &quot;undef&quot;, or the file does not exist, then a header will be created.</dd> 
<dt>include =&gt; 'NO'|'INLINE'|'ATTACH'</dt> 
 
<dt>max_signature =&gt; INTEGER</dt> 
 
<dt>message_type =&gt; CLASS</dt> 
 
<dt>postlude =&gt; $body|\@lines</dt> 
 
<dt>prelude =&gt; $body|\@lines</dt> 
 
<dt>quote =&gt; CODE|STRING</dt> 
 
<dt>signature =&gt; $body|$message</dt> 
 
<dt>strip_signature =&gt; REGEXP|STRING|CODE</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>replyPrelude</b>( [STRING|$field|$address|\@addrs|\@fields] )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply</dd> 
<dt>$any-&gt;<b>replySubject</b>(STRING)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Reply</dd> 
<dt>$obj-&gt;<b>sign</b>(%options)</dt> 
<dd>Add a signature (a few extra lines) to the message.  <pre> -Option   --Default
  File       undef
  Signature  ''
    </pre> </dd>
</dl> <dl> 
<dt>File =&gt; $filename</dt> 
<dd>Specifies a filename where the signature is in.</dd> 
<dt>Signature =&gt; STRING|\@lines</dt> 
<dd>The signature in memory.</dd>
</dl>  <h3>The message</h3>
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
<dd>Prints the whole message to the specified $fh, which default to STDOUT. This calls <b>Mail::Message::print()</b>. Improves base, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>send</b>($type, %options)</dt> 
<dd>Send via Mail Transfer Agents (MUA). These will be handled by various Mail::Transport::Send extensions. The &quot;test&quot; $type is not supported. Improves base, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>toplevel</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>write</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd>
</dl> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>(\@lines)</dt> 
<dd>Add header lines, which simply calls Mail::Message::Head::add() on the header for each specified LINE. The last added LINE is returned.</dd> 
<dt>$obj-&gt;<b>bcc</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>cc</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>clean_header</b>()</dt> 
<dd>Not to be used, replaced by <b>header()</b>.</dd> 
<dt>$obj-&gt;<b>combine</b>( $tag, [$with] )</dt> 
<dd>Not implemented, because I see no use for it.</dd> 
<dt>$obj-&gt;<b>date</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>delete</b>( $name, [$index]] )</dt> 
<dd>Delete the fields with the specified $name. The deleted fields are returned. <p>BE WARNED: if no $name is specified, the &quot;delete&quot; is interpreted as the deletion of the message in a folder, so <b>Mail::Box::Message::delete()</b> will be called. This may have no negative effect at all...</p> <p>Calls <b>Mail::Message::Replace::MailHeader::delete()</b> Improves base, see &quot;Flags&quot; in Mail::Message</p> </dd> 
<dt>$obj-&gt;<b>destinations</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>fold</b>( [$length] )</dt> 
<dd>Fold all the fields to a certain maximum $length. Implemented by <b>Mail::Message::Replace::MailHeader::fold()</b></dd> 
<dt>$obj-&gt;<b>fold_length</b>( [[$tag], $length] )</dt> 
<dd>Set the maximum line $length. $tag is ignored. Implemented by <b>Mail::Message::Replace::MailHeader::fold_length()</b></dd> 
<dt>$obj-&gt;<b>from</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Get all the header fields with the specified $name. In scalar context, only the first fitting $name is returned. Even when only one $name is specified, multiple lines may be returned: some fields appear more than once in a header. Calls <b>Mail::Message::Replace::MailHeader::get()</b> Improves base, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>guessTimestamp</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>head</b>( [$head] )</dt> 
<dd>Returns the head of the message, or creates an empty one if none is defined. The $head argument, which sets the header, is not available for Mail::Internet, but is there to be compatible with the &quot;head&quot; method of Mail::Message. Improves base, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>header</b>( [\@lines] )</dt> 
<dd>Optionally reads a header from the ARRAY of lines, and then returns those fields as array-ref nicely folded. Implemented by <b>Mail::Message::Replace::MailHeader::header()</b></dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>print_header</b>($fh)</dt> 
<dd>Calls <b>Mail::Message::Head::Complete::print()</b>.</dd> 
<dt>$obj-&gt;<b>replace</b>( $tag, $line, [$index] )</dt> 
<dd>Adds LINES to the header, but removes fields with the same name if they already exist. Calls <b>Mail::Message::Replace::MailHeader::replace()</b></dd> 
<dt>$obj-&gt;<b>sender</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>study</b>($fieldname)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>subject</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>tidy_headers</b>()</dt> 
<dd>No effect anymore (always performed).</dd> 
<dt>$obj-&gt;<b>timestamp</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>to</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message</dd>
</dl> <h3>The body</h3>
<p>Extends &quot;The body&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>body</b>($lines|@lines)</dt> 
<dd>Returns an ARRAY of lines, representing the body. With arguments, a new body will be created. In Mail::Internet, the body is not an object but a simple array. <p>BE WARNED: this overrules the <b>Mail::Message::body()</b> method, which may cause some confusion. Use <b>bodyObject()</b> to get access to that body's data. Improves base, see &quot;The body&quot; in Mail::Message</p> </dd> 
<dt>$obj-&gt;<b>bodyObject</b>( [$body] )</dt> 
<dd>Calls <b>Mail::Message::body()</b>, because that &quot;body&quot; method is overruled by the one which has a Mail::Internet compatible interface.</dd> 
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
<dt>$obj-&gt;<b>print_body</b>( [$fh] )</dt> 
<dd>Prints the body to the specified $fh, which defaults to STDOUT. This calls <b>Mail::Message::Body::print()</b>.</dd> 
<dt>$obj-&gt;<b>remove_sig</b>( [$nrlines] )</dt> 
<dd>Remove the signature of a message with a maximum of $nrlines lines, which defaults to 10. The work is done on the decoded body content, by <b>Mail::Message::Body::stripSignature()</b>.</dd> 
<dt>$obj-&gt;<b>smtpsend</b>(%options)</dt> 
<dd>This method is calling <b>Mail::Message::send()</b> via &quot;smtp&quot;, which is implemented in Mail::Transport::SMTP. The implementation is slightly different, so this method is not 100% compliant.  <pre> -Option  --Default
  Debug     false
  Hello     &lt;helo_domain from Net::Config&gt;
  Host      $ENV{SMTPHOSTS} or from Net::Config
  MailFrom  $ENV{MAILADDRESS} or $ENV{USER}
  Port      25
    </pre> </dd>
</dl> <dl> 
<dt>Debug =&gt; BOOLEAN</dt> 
 
<dt>Hello =&gt; STRING</dt> 
 
<dt>Host =&gt; $hostname</dt> 
<dd>Only the first detected $hostname is taken, so differs from the original implementation.</dd> 
<dt>MailFrom =&gt; STRING</dt> 
<dd>Your e-mail address. This simulated Mail::Internet object does not try to create an e-mail address from the sendmail configuration file, because that is generally a bad idea in environments with virtual hosts, as we have now-adays.</dd> 
<dt>Port =&gt; INTEGER</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>tidy_body</b>()</dt> 
<dd>Removes blank lines from begin and end of the body.</dd>
</dl> <h3>Flags</h3>
<p>Extends &quot;Flags&quot; in Mail::Message.</p>
<dl> 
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
<dt>$obj-&gt;<b>as_mbox_string</b>()</dt> 
<dd>Returns the whole message as one string, which can be included in an MBOX folder (while not using Mail::Box::Mbox). Lines in the body which start with &quot;From &quot; are escaped with an &gt;.</dd> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>printStructure</b>( [$fh|undef],[$indent] )</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd>
</dl> <h3>The nasty bits</h3>
<dl> 
<dt>$any-&gt;<b>isa</b>($class)</dt> 
<dd>Of course, the isa() class inheritance check should not see our nasty trick.</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clonedFrom</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>coerce</b>($message)</dt> 
<dd>Coerce (adapt type) of the specified $message (anything <b>Mail::Message::coerce()</b> accepts) into an Mail::Internet simulating object. Improves base, see &quot;Internals&quot; in Mail::Message</dd> 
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
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Message</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot include forward source as $kind.</dt> 
<dd>Unknown alternative for the forward(include). Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, &quot;ATTACH&quot;, and &quot;ENCAPSULATE&quot;. Cast by forward()</dd> 
<dt>Error: Mail::Internet does not support $what data.</dt> 
<dd>The data can only be a file handle or an ARRAY. Other data types are not supported (see <b>read()</b> if you want to have more). Cast by new()</dd> 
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
<dt>Error: no rebuild rule $name defined.</dt> 
<dd>Cast by rebuild()</dd> 
<dt>Error: only <b>build()</b> Mail::Message's; they are not in a folder yet.</dt> 
<dd>You may wish to construct a message to be stored in a some kind of folder, but you need to do that in two steps. First, create a normal Mail::Message, and then add it to the folder. During this <b>Mail::Box::addMessage()</b> process, the message will get <b>coerce()</b>-d into the right message type, adding storage information and the like. Cast by build()</dd> 
<dt>Error: select parts via '$what'?</dt> 
<dd>Cast by parts()</dd> 
<dt>Warning: skipped unknown key '$key' in build.</dt> 
<dd>Cast by build()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
