---
title: "Mail::Message(3)"
name: "mail-message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message/"
description: "Mail::Message – general message object"
---

<p>Mail::Message – general message object</p> <h2>INHERITANCE</h2>
<pre> Mail::Message has extra code in
   Mail::Message::Construct
   Mail::Message::Construct::Bounce
   Mail::Message::Construct::Build
   Mail::Message::Construct::Forward
   Mail::Message::Construct::Read
   Mail::Message::Construct::Rebuild
   Mail::Message::Construct::Reply
   Mail::Message::Construct::Text
 Mail::Message
   is a Mail::Reporter
 Mail::Message is extended by
   Mail::Box::Message
   Mail::Message::Dummy
   Mail::Message::Part
   Mail::Message::Replace::MailInternet
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr     = Mail::Box::Manager-&gt;new;
  my $folder  = $mgr-&gt;open(folder =&gt; 'INBOX');
  my $msg     = $folder-&gt;message(2);   # $msg is a Mail::Message
  my $subject = $msg-&gt;subject;         # The message's subject
  my @cc      = $msg-&gt;cc;              # List of Mail::Address'es
  my $head    = $msg-&gt;head;            # Mail::Message::Head
  my $body    = $msg-&gt;decoded;         # Mail::Message::Body
  $msg-&gt;decoded-&gt;print($outfile);
  # Send a simple email
  Mail::Message-&gt;build(
    To             =&gt; 'you@example.com',
    From           =&gt; 'me@example.com',
    Subject        =&gt; "My subject",
    data           =&gt; "Some plain text content.\n"
  )-&gt;send(via =&gt; 'postfix');
  # See related Mail::Message::Construct::* manuals
  my $msg       = Mail::Message-&gt;read(\@lines);
  my $reply_msg = $msg-&gt;reply(...);
  my $frwd_msg  = $msg-&gt;forward(...);
  my $bounce    = $msg-&gt;bounce(...);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Mail::Message&quot; object is a container for MIME-encoded message information, as defined by RFC2822. Everything what is not specificaly related to storing the messages in mailboxes (folders) is implemented in this class. Methods which are related to folders is implemented in the Mail::Box::Message extension.</p>
<p>The main methods are <b>get()</b>, to get information from a message header field, and <b>decoded()</b> to get the intended content of a message. But there are many more which can assist your program.</p>
<p>Complex message handling, like construction of replies and forwards, are implemented in separate packages which are autoloaded into this class. This means you can simply use these methods as if they are part of this class. Those package add functionality to all kinds of message objects.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options)</dt> 
<dd>Create a copy of this message. Returned is a &quot;Mail::Message&quot; object. The head and body are taken. Labels are copied with the message, but the delete and modified flags are not. <p>BE WARNED: the clone of any kind of message (or a message part) will <b>always</b> be a &quot;Mail::Message&quot; object. For example, a Mail::Box::Message's clone is detached from the folder of its original. When you use <b>Mail::Box::addMessage()</b> with the cloned message at hand, then the clone will automatically be coerced into the right message type to be added.</p> <p>See also <b>Mail::Box::Message::copyTo()</b> and <b>Mail::Box::Message::moveTo()</b>.</p>  <pre> -Option      --Default
  shallow       false
  shallow_body  false
  shallow_head  false
    </pre> </dd>
</dl> <dl> 
<dt>shallow =&gt; BOOLEAN</dt> 
<dd>When a shallow clone is made, the header and body of the message will not be cloned, but shared. This is quite dangerous: for instance in some folder types, the header fields are used to store folder flags. When one of both shallow clones change the flags, that will update the header and thereby be visible in both. <p>There are situations where a shallow clone can be used safely. For instance, when <b>Mail::Box::Message::moveTo()</b> is used and you are sure that the original message cannot get undeleted after the move.</p> </dd> 
<dt>shallow_body =&gt; BOOLEAN</dt> 
<dd>A rather safe bet, because you are not allowed to modify the body of a message: you may only set a new body with <b>body()</b>.</dd> 
<dt>shallow_head =&gt; BOOLEAN</dt> 
<dd>Only the head is reused, not the body. This is probably a bad choice, because the header fields can be updated, for instance when labels change.</dd>
</dl> <p>» example: of cloning</p>

<pre>  my $copy = $msg-&gt;clone;
</pre> <dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Default
  body        undef
  body_type   Mail::Message::Body::Lines
  deleted     false
  field_type  undef
  head        undef
  head_type   Mail::Message::Head::Complete
  labels      +{}
  messageId   undef
  message_id  undef
  modified    false
  trusted     false
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; $object</dt> 
<dd>Instantiate the message with a body which has been created somewhere before the message is constructed. The $object must be a sub-class of Mail::Message::Body. See also <b>body()</b> and <b>storeBody()</b>.</dd> 
<dt>body_type =&gt; $class</dt> 
<dd>Default type of body to be created for <b>readBody()</b>.</dd> 
<dt>deleted =&gt; BOOLEAN</dt> 
<dd>Is the file deleted from the start?</dd> 
<dt>field_type =&gt; $class</dt> 
 
<dt>head =&gt; $object</dt> 
<dd>Instantiate the message with a head which has been created somewhere before the message is constructed. The $object must be a (sub-)class of Mail::Message::Head. See also <b>head()</b>.</dd> 
<dt>head_type =&gt; $class</dt> 
<dd>Default type of head to be created for <b>readHead()</b>.</dd> 
<dt>labels =&gt; \@pairs|\%settings</dt> 
<dd>Initial %settings of the labels. In case of Mail::Box::Message type objectss, this shall reflect the state the message is in inside the folder. For newly constructed Mail::Message objectss, this may be anything you want, because <b>coerce()</b> will take care of the folder specifics once the message is added to one.</dd> 
<dt>messageId =&gt; $id</dt> 
<dd>Deprecated alternative to &quot;message_id&quot;.</dd> 
<dt>message_id =&gt; $id</dt> 
<dd>[4.05] The $id string on which this message can be recognized. If none specified and not defined in the header --but one is needed-- there will be one assigned to the message to be able to pass unique message-ids between objects.</dd> 
<dt>modified =&gt; BOOLEAN</dt> 
<dd>Flags this message as being modified from the beginning on. Usually, modification is auto-detected, but there may be reasons to be extra explicit.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
<dd>Is this message from a trusted source? If not, the content must be checked before use. This checking will be performed when the body data is decoded or used for transmission.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>bodyType</b>()</dt> 
<dd>[4.05] The class to contain the text of normal bodies. This can be Mail::Message::Body::Lines (default, kept in an ARRAY of lines), Mail::Message::Body::String (kept in a single string), or Mail::Message::Body::File (kept externally in a file). The multipart and nested body types are not configured here.</dd> 
<dt>$obj-&gt;<b>fieldType</b>()</dt> 
<dd>[4.05] The class used to manange the field in the header. This is either Mail::Message::Field::Fast or Mail::Message::Field::Full. Defaults to the preference of the used head class (&quot;::Fast&quot;).</dd> 
<dt>$obj-&gt;<b>headType</b>()</dt> 
<dd>[4.05] The class used to administer the header fields. This is either Mail::Message::Head::Complete (default) or Mail::Message::Head::Partial.</dd> 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Retrieve the message's id. Every message has a unique message-id. This id is used mainly for recognizing discussion threads.</dd>
</dl> <h3>Constructing a message</h3>
<p>Complex construction of messages is implemented in different Perl modules, which have their own manual page. Although coded in separate files and described in separate manuals, they are all directly addressable from the Mail::Message class.</p>
<dl> 
<dt>$obj-&gt;<b>bounce</b>( [&lt;$rg_object|%options&gt;] )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Bounce</dd> 
<dt>$class-&gt;<b>build</b>( [$message|$part|$body], @fields, %options )</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build</dd> 
<dt>$class-&gt;<b>buildFromBody</b>($body, [$head], $headers)</dt> 
<dd>Inherited, see &quot;Constructing a message&quot; in Mail::Message::Construct::Build</dd> 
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
<dl> 
<dt>$obj-&gt;<b>container</b>()</dt> 
<dd>If the message is a part of another message, &quot;container&quot; returns the reference to the containing body. <p>» example:</p>  <pre>  my Mail::Message $msg = ...
  unless $msg-&gt;body-&gt;isMultipart or return;
  my $part   = $msg-&gt;body-&gt;part(2);
  $part-&gt;body-&gt;isMultipart or return;
  my $nested = $part-&gt;body-&gt;part(3);
  $nested-&gt;container;  # returns $msg-&gt;body
  $nested-&gt;toplevel;   # returns $msg
  $msg-&gt;container;     # returns undef
  $msg-&gt;toplevel;      # returns $msg
  $msg-&gt;isPart;        # returns false
  $part-&gt;isPart;       # returns true
    </pre> </dd> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Return &quot;true&quot; when the printed message has a trailing &quot;\n&quot;. In rare cases, that's not the case. For instance, when the body is read from a file which was generated without trailing new-line.</dd> 
<dt>$obj-&gt;<b>isDummy</b>()</dt> 
<dd>Dummy messages are used to fill holes in linked-list and such, where only a message-id is known, but not the place of the header of body data. <p>This method is also available for Mail::Message::Dummy objects, where this will return &quot;true&quot;. On any extension of &quot;Mail::Message&quot;, this will return &quot;false&quot;.</p> </dd> 
<dt>$obj-&gt;<b>isPart</b>()</dt> 
<dd>Returns &quot;true&quot; if the message is a part of another message. This is the case for Mail::Message::Part extensions of &quot;Mail::Message&quot;.</dd> 
<dt>$obj-&gt;<b>partNumber</b>()</dt> 
<dd>Returns a string representing the location of this part. In case the top message is a single message, '&quot;undef&quot;' is returned. When it is a multipart, '1' up to the number of multiparts is returned. A multi-level nested part may for instance return '2.5.1'. <p>Usually, this string is very short. Numbering follows the IMAP4 design, see RFC2060 section 6.4.5.</p> </dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the message to the $fh (file handle), which defaults to the selected filehandle, without the encapsulation sometimes required by a folder <p>» example:</p>  <pre>  $message-&gt;print(\*STDERR);  # to the error output
  $message-&gt;print;            # to the selected file
  my $out = IO::File-&gt;new('out', 'w');
  $message-&gt;print($out);      # no encapsulation: no folder
  $message-&gt;write($out);      # with encapsulation: is folder.
    </pre> </dd> 
<dt>$obj-&gt;<b>send</b>( [$mailer], %options )</dt> 
<dd>Transmit the message to anything outside this Perl program. Returns &quot;false&quot; when sending failed even after retries. <p>The optional $mailer is a Mail::Transport::Send object. When the $mailer is not specified, one will be created and kept as default for the next messages as well.</p> <p>The %options are mailer specific, and a mixture of what is usable for the creation of the mailer object and the sending itself. Therefore, see for possible options <b>Mail::Transport::Send::new()</b> and <b>Mail::Transport::Send::send()</b>. That object also provides a trySend() method which gives more low-level control.</p> <p>See &quot;examples/send.pl&quot; in the distribution of Mail::Box.</p> <p>» example:</p>  <pre>  $message-&gt;send;
  # is short (but little less flexibile) for
  my $mailer = Mail::Transport::SMTP-&gt;new(@smtpopts);
  $mailer-&gt;send($message, @sendopts);
    </pre> <p>» example:</p>  <pre>  $message-&gt;send(via =&gt; 'sendmail')
    </pre> </dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Returns an estimated size of the whole message in bytes. In many occasions, the functions which process the message further, for instance <b>send()</b> or <b>print()</b> will need to add/change header lines or add CR characters, so the size is only an estimate with a few percent margin of the real result. <p>The computation assumes that each line ending is represented by one character (like UNIX, MacOS, and sometimes Cygwin), and not two characters (like Windows and sometimes Cygwin). If you write the message to file on a system which uses CR and LF to end a single line (all Windows versions), the result in that file will be at least <b>nrLines()</b> larger than this method returns.</p> </dd> 
<dt>$obj-&gt;<b>toplevel</b>()</dt> 
<dd>Returns a reference to the main message, which will be the current message if the message is not part of another message.</dd> 
<dt>$obj-&gt;<b>write</b>( [$fh] )</dt> 
<dd>Write the message to the FILE-HANDLE, which defaults to the selected $fh, with all surrounding information which is needed to put it correctly in a folder file. <p>In most cases, the result of &quot;write&quot; will be the same as with <b>print()</b>. The main exception is for Mbox folder messages, which will get printed with their leading 'From ' line and a trailing blank. Each line of their body which starts with 'From ' will have an '&gt;' added in front.</p> </dd>
</dl> <h3>The header</h3>
<dl> 
<dt>$obj-&gt;<b>bcc</b>()</dt> 
<dd>Returns the addresses which are specified on the &quot;Bcc&quot; header line (or lines) A list of Mail::Address objects is returned. &quot;Bcc&quot; stands for <i>Blind Carbon Copy</i>: destinations of the message which are not listed in the messages actually sent. So, this field will be empty for received messages, but may be present in messages you construct yourself.</dd> 
<dt>$obj-&gt;<b>cc</b>()</dt> 
<dd>Returns the addresses which are specified on the &quot;Cc&quot; header line (or lines) A list of Mail::Address objects is returned. &quot;Cc&quot; stands for <i>Carbon Copy</i>; the people addressed on this line receive the message informational, and are usually not expected to reply on its content.</dd> 
<dt>$obj-&gt;<b>date</b>()</dt> 
<dd>Method has been removed for reasons of consistency. Use <b>timestamp()</b> or &quot;$msg-&gt;head-&gt;get('Date')&quot;.</dd> 
<dt>$obj-&gt;<b>destinations</b>()</dt> 
<dd>Returns a list of Mail::Address objects which contains the combined info of active &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; addresses. Double addresses are removed if detectable.</dd> 
<dt>$obj-&gt;<b>from</b>()</dt> 
<dd>Returns the addresses from the senders. It is possible to have more than one address specified in the &quot;From&quot; field of the message, according to the specification. Therefore a list of Mail::Address objects is returned, which usually has length 1. <p>If you need only one address from a sender, for instance to create a &quot;original message by&quot; line in constructed forwarded message body, then use <b>sender()</b>.</p> <p>» example: using <b>from()</b> to get all sender addresses</p>  <pre>  my @from = $message-&gt;from;
    </pre> </dd> 
<dt>$obj-&gt;<b>get</b>($fieldname)</dt> 
<dd>Returns the value which is stored in the header field with the specified name. The $fieldname is case insensitive. The <i>unfolded body</i> of the field is returned, stripped from any attributes. See <b>Mail::Message::Field::body()</b>. <p>If the field has multiple appearances in the header, only the last instance is returned. If you need more complex handing of fields, then call <b>Mail::Message::Head::get()</b> yourself. See <b>study()</b> when you want to be smart, doing the better (but slower) job.</p> <p>» example: the <b>get()</b> short-cut for header fields</p>  <pre>  print $msg-&gt;get('Content-Type'), &quot;\n&quot;;
  # is equivalent to:
  print $msg-&gt;head-&gt;get('Content-Type')-&gt;body, &quot;\n&quot;;
    </pre> </dd> 
<dt>$obj-&gt;<b>guessTimestamp</b>()</dt> 
<dd>Return an estimate on the time this message was sent. The data is derived from the header, where it can be derived from the &quot;date&quot; and &quot;received&quot; lines. For MBox-like folders you may get the date from the from-line as well. <p>This method may return &quot;undef&quot; if the header is not parsed or only partially known. If you require a time, then use the <b>timestamp()</b> method, described below.</p> <p>» example: using <b>guessTimestamp()</b> to get a transmission date</p>  <pre>  print &quot;Receipt &quot;, ($message-&gt;timestamp || 'unknown'), &quot;\n&quot;;
    </pre> </dd> 
<dt>$obj-&gt;<b>head</b>( [$head] )</dt> 
<dd>Return (optionally after setting) the $head of this message. The head must be an (sub-)class of Mail::Message::Head. When the head is added, status information is taken from it and transformed into labels. More labels can be added by the LABELS hash. They are added later. <p>» example:</p>  <pre>  my $header = Mail::Message::Head-&gt;new;
  $msg-&gt;head($header);    # set
  my $head = $msg-&gt;head;  # get
    </pre> </dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Returns the number of lines used for the whole message.</dd> 
<dt>$obj-&gt;<b>sender</b>()</dt> 
<dd>Returns exactly one address, which is the originator of this message. The returned Mail::Address object is taken from the &quot;Sender&quot; header field, unless that field does not exists, in which case the first address from the &quot;From&quot; field is taken. If none of both provide an address, &quot;undef&quot; is returned. <p>» example: using <b>sender()</b> to get exactly one sender address</p>  <pre>  my $sender = $message-&gt;sender;
  print &quot;Reply to: &quot;, $sender-&gt;format, &quot;\n&quot; if defined $sender;
    </pre> </dd> 
<dt>$obj-&gt;<b>study</b>($fieldname)</dt> 
<dd>Study the content of a field, like <b>get()</b> does, with as main difference that a Mail::Message::Field::Full object is returned. These objects stringify to an utf8 decoded representation of the data contained in the field, where <b>get()</b> does not decode. When the field does not exist, then &quot;undef&quot; is returned. See <b>Mail::Message::Field::study()</b>. <p>» example: the <b>study()</b> short-cut for header fields</p>  <pre>  print $msg-&gt;study('to'), &quot;\n&quot;;
  # is equivalent to:
  print $msg-&gt;head-&gt;study('to'), &quot;\n&quot;;       # and
  print $msg-&gt;head-&gt;get('to')-&gt;study, &quot;\n&quot;;
  # or better:
  if(my $to = $msg-&gt;study('to')) { print &quot;$to\n&quot; }
  if(my $to = $msg-&gt;get('to')) { print $to-&gt;study, &quot;\n&quot; }
    </pre> </dd> 
<dt>$obj-&gt;<b>subject</b>()</dt> 
<dd>Returns the message's subject, or the empty string. The subject may have encoded characters in it; use <b>study()</b> to get rit of that. <p>» example: using <b>subject()</b> to get the message's subject</p>  <pre>  print $msg-&gt;subject;
  print $msg-&gt;study('subject');
    </pre> </dd> 
<dt>$obj-&gt;<b>timestamp</b>()</dt> 
<dd>Get a good timestamp for the message, doesn't matter how much work it is. The value returned is compatible with the platform dependent result of function <b>time()</b>. <p>In these days, the timestamp as supplied by the message (in the &quot;Date&quot; field) is not trustable at all: many spammers produce illegal or unreal dates to influence their location in the displayed folder.</p> <p>To start, the received headers are tried for a date (see <b>Mail::Message::Head::Complete::recvstamp()</b>) and only then the &quot;Date&quot; field. In very rare cases, only with some locally produced messages, no stamp can be found.</p> </dd> 
<dt>$obj-&gt;<b>to</b>()</dt> 
<dd>Returns the addresses which are specified on the &quot;To&quot; header line (or lines). A list of Mail::Address objects is returned. The people addressed here are the targets of the content, and should read it contents carefully. <p>» example: using <b>to()</b> to get all primar destination addresses</p>  <pre>  my @to = $message-&gt;to;
    </pre> </dd>
</dl> <h3>The body</h3>
<dl> 
<dt>$obj-&gt;<b>body</b>( [$body] )</dt> 
<dd>Return the body of this message. BE WARNED that this returns you an object which may be encoded: use <b>decoded()</b> to get a body with usable data. <p>With options, a new $body is set for this message. This is <b>not</b> for normal use unless you understand the consequences: you change the message content without changing the message-ID. The right way to go is via</p>  <pre>  $message = Mail::Message-&gt;buildFromBody($body);  # or
  $message = Mail::Message-&gt;build($body);          # or
  $message = $origmsg-&gt;forward(body =&gt; $body);
    </pre> <p>The $body must be an (sub-)class of Mail::Message::Body. In this case, information from the specified body will be copied into the header. The body object will be encoded if needed, because messages written to file or transmitted shall not contain binary data. The converted body is returned.</p> <p>When $body is &quot;undef&quot;, the current message body will be dissected from the message. All relation will be cut. The body is returned, and can be connected to a different message.</p> <p>» example:</p>  <pre>  my $body      = $msg-&gt;body;
  my @encoded   = $msg-&gt;body-&gt;lines;
  my $new       = Mail::Message::Body-&gt;new(mime_type =&gt; 'text/html');
  my $converted = $msg-&gt;body($new);
    </pre> </dd> 
<dt>$obj-&gt;<b>contentType</b>()</dt> 
<dd>Returns the content type header line, or &quot;text/plain&quot; if it is not defined. The parameters will be stripped off.</dd> 
<dt>$obj-&gt;<b>decoded</b>(%options)</dt> 
<dd>Decodes the body of this message, and returns it as a body object. Short for &quot;$msg-&gt;body-&gt;decoded&quot; All %options are passed-on.</dd> 
<dt>$obj-&gt;<b>encode</b>(%options)</dt> 
<dd>Encode the message to a certain format. Read the details in the dedicated manual page Mail::Message::Body::Encode. The %options which can be specified here are those of the <b>Mail::Message::Body::encode()</b> method.</dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Check whether this message is a multipart message (has attachments). To find this out, we need at least the header of the message; there is no need to read the body of the message to detect this.</dd> 
<dt>$obj-&gt;<b>isNested</b>()</dt> 
<dd>Returns &quot;true&quot; for &quot;message/rfc822&quot; messages and message parts.</dd> 
<dt>$obj-&gt;<b>parts</b>( [&lt;'ALL'|'ACTIVE'|'DELETED'|'RECURSE'|$filter&gt;] )</dt> 
<dd>Returns the <i>parts</i> of this message. Maybe a bit inconvenient: it returns the message itself when it is not a multipart. <p>Usually, the term <i>part</i> is used with <i>multipart</i> messages: messages which are encapsulated in the body of a message. To abstract this concept: this method will return you all header-body combinations which are stored within this message <b>except</b> the multipart and message/rfc822 wrappers. Objects returned are &quot;Mail::Message&quot;'s and Mail::Message::Part's.</p> <p>The option default to '&quot;ALL&quot;', which will return the message itself for single-parts, the nested content of a message/rfc822 object, respectively the parts of a multipart without recursion. In case of '&quot;RECURSE&quot;', the parts of multiparts will be collected recursively. This option cannot be combined with the other options, which you may want: it that case you have to test yourself.</p> <p>'&quot;ACTIVE&quot;' and '&quot;DELETED&quot;' check for the deleted flag on messages and message parts. The $filter is a code reference, which is called for each part of the message; each part as &quot;RECURSE&quot; would return.</p> <p>» example:</p>  <pre>  my @parts = $msg-&gt;parts;           # $msg not multipart: returns ($msg)
  my $parts = $msg-&gt;parts('ACTIVE'); # returns ($msg)
  $msg-&gt;delete;
  my @parts = $msg-&gt;parts;           # returns ($msg)
  my $parts = $msg-&gt;parts('ACTIVE'); # returns ()
    </pre> </dd>
</dl> <h3>Flags</h3>
<dl> 
<dt>$obj-&gt;<b>delete</b>()</dt> 
<dd>Flag the message to be deleted, which is a shortcut for <br/> $msg-&gt;label(deleted =&gt; time); The real deletion only takes place on a synchronization of the folder. See <b>deleted()</b> as well. <p>The time stamp of the moment of deletion is stored as value, but that is not always preserved in the folder (depends on the implementation). When the same message is deleted more than once, the first time stamp will stay.</p> <p>» example:</p>  <pre>  $message-&gt;delete;
  $message-&gt;deleted(1);  # exactly the same
  $message-&gt;label(deleted =&gt; 1);
  delete $message;
    </pre> </dd> 
<dt>$obj-&gt;<b>deleted</b>( [BOOLEAN] )</dt> 
<dd>Set the delete flag for this message. Without argument, the method returns the same as <b>isDeleted()</b>, which is preferred. When a &quot;true&quot; value is given, <b>delete()</b> is called. <p>» example:</p>  <pre>  $message-&gt;deleted(1);          # delete
  $message-&gt;delete;              # delete (preferred)
  $message-&gt;deleted(0);          # undelete
  if($message-&gt;deleted) {...}    # check
  if($message-&gt;isDeleted) {...}  # check (preferred)
    </pre> </dd> 
<dt>$obj-&gt;<b>isDeleted</b>()</dt> 
<dd>Short-cut for <br/> $msg-&gt;label('deleted') <p>For some folder types, you will get the time of deletion in return. This depends on the implementation.</p> <p>» example:</p>  <pre>  next if $message-&gt;isDeleted;
  if(my $when = $message-&gt;isDeleted) {
     print scalar localtime $when;
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Returns whether this message is flagged as being modified. Modifications are changes in header lines, when a new body is set to the message (dangerous), or when labels change.</dd> 
<dt>$obj-&gt;<b>label</b>($label|PAIRS)</dt> 
<dd>Return the value of the $label, optionally after setting some values. In case of setting values, you specify key-value &quot;PAIRS&quot;. <p>Labels are used to store knowledge about handling of the message within the folder. Flags about whether a message was read, replied to, or scheduled for deletion.</p> <p>Some labels are taken from the header's &quot;Status&quot; and &quot;X-Status&quot; lines. Folder types like MH define a separate label file, and Maildir adds letters to the message filename. But the MailBox labels are always the same.</p> <p>» example:</p>  <pre>  print $message-&gt;label('seen');
  if($message-&gt;label('seen')) {...};
  $message-&gt;label(seen =&gt; 1);
  $message-&gt;label(deleted =&gt; 1);  # same as $message-&gt;delete
    </pre> </dd> 
<dt>$obj-&gt;<b>labels</b>()</dt> 
<dd>Returns all known labels. In SCALAR context, it returns the knowledge as reference to a hash. This is a reference to the original data, but you shall *not* change that data directly: call &quot;label&quot; for changes! <p>In LIST context, you get a list of names which are defined. Be warned that they will not all evaluate to &quot;true&quot;, although most of them will.</p> </dd> 
<dt>$obj-&gt;<b>labelsToStatus</b>()</dt> 
<dd>When the labels were changed, that may effect the &quot;Status&quot; and/or &quot;X-Status&quot; header lines of mbox messages. Read about the relation between these fields and the labels in the DETAILS chapter. <p>The method will carefully only affect the result of <b>modified()</b> when there is a real change of flags, so not for each call to <b>label()</b>.</p> </dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Returns (optionally after setting) whether this message is flagged as being modified. See <b>isModified()</b>.</dd> 
<dt>$obj-&gt;<b>statusToLabels</b>()</dt> 
<dd>Update the labels according the status lines in the header. See the description in the DETAILS chapter.</dd>
</dl> <h3>The whole message as text</h3>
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
<dl> 
<dt>$obj-&gt;<b>clonedFrom</b>()</dt> 
<dd>Returns the message which is the original of this message, when this was created by a <b>clone()</b> operation.</dd> 
<dt>$class-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Coerce a $message into a Mail::Message. In some occasions, for instance where you add a message to a folder, this coercion is automatically called to ensure that the correct message type is stored. <p>The coerced message is returned on success, otherwise &quot;undef&quot;. The coerced message may be a reblessed version of the original message or a new object. In case the message has to be specialized, for instance from a general Mail::Message into a Mail::Box::Mbox::Message, no copy is needed. However, to coerce a Mail::Internet object into a Mail::Message, a lot of copying and converting will take place.</p> <p>Valid MESSAGEs which can be coerced into Mail::Message objects are of type</p> </dd>
</dl> <ul> <li>Any type of Mail::Box::Message</li> <li>MIME::Entity objects, using Mail::Message::Convert::MimeEntity</li> <li>Mail::Internet objects, using Mail::Message::Convert::MailInternet</li> <li>Email::Simple objects, using Mail::Message::Convert::EmailSimple</li> <li>Email::Abstract objects</li>
</ul> <p>Mail::Message::Part's, which are extensions of &quot;Mail::Message&quot;'s, can also be coerced directly from a Mail::Message::Body.</p>
<p>» example:</p>

<pre>  my $folder  = Mail::Box::Mbox-&gt;new;
  my $message = Mail::Message-&gt;build(...);
  my $coerced = Mail::Box::Mbox::Message-&gt;coerce($message);
  $folder-&gt;addMessage($coerced);
  # simpler replacement for the previous two lines:
  my $coerced = $folder-&gt;addMessage($message);
</pre> <dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Check whether the message is delayed (not yet read from file). Returns &quot;true&quot; or &quot;false&quot;, dependent on the body type.</dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
<dd>[4.05] Returns whether the message comes from an external source, which requires extra checking. Trusted messages must have correct use of CRLF.</dd> 
<dt>$obj-&gt;<b>readBody</b>( $parser, $head, [$bodytype] )</dt> 
<dd>Read a body of a message. The $parser is the access to the folder's file, and the $head is already read. Information from the $head is used to create expectations about the message's length, but also to determine the mime-type and encodings of the body data. <p>The $bodytype determines which kind of body will be made and defaults to the value specified by new(body_type). $bodytype may be the name of a body class, or a reference to a routine which returns the body's class when passed the $head as only argument.</p> </dd> 
<dt>$obj-&gt;<b>readFromParser</b>( $parser, [$bodytype] )</dt> 
<dd>Read one message from file. The $parser is opened on the file. First <b>readHead()</b> is called, and the head is stored in the message. Then <b>readBody()</b> is called, to produce a body. Also the body is added to the message without decodings being done. <p>The optional $bodytype may be a body class or a reference to a code which returns a body-class based on the header.</p> </dd> 
<dt>$obj-&gt;<b>readHead</b>( $parser, [$class] )</dt> 
<dd>Read a head into an object of the specified $class. The $class defaults to new(head_type). The $parser is the access to the folder's file.</dd> 
<dt>$obj-&gt;<b>recursiveRebuildPart</b>($part, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Construct::Rebuild</dd> 
<dt>$obj-&gt;<b>storeBody</b>($body)</dt> 
<dd>Where the <b>body()</b> method can be used to set and get a body, with all the necessary checks, this method is bluntly adding the specified body to the message. No conversions, no checking.</dd> 
<dt>$obj-&gt;<b>takeMessageId</b>( [STRING] )</dt> 
<dd>Take the message-id from the &quot;STRING&quot;, or create one when the &quot;undef&quot; is specified. If not &quot;STRING&quot; nor &quot;undef&quot; is given, the current header of the message is requested for the value of the 'Message-ID' field. <p>Angles (if present) are removed from the id.</p> </dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Message::Construct</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$any-&gt;<b>shortSize</b>( [$value] )</dt> 
<dd>Represent an integer $value representing the size of file or memory, (which can be large) into a short string using M and K (Megabytes and Kilobytes). Without $value, the size of the message head is used.</dd> 
<dt>$obj-&gt;<b>shortString</b>()</dt> 
<dd>Convert the message header to a short string (without trailing newline), representing the most important facts (for debugging purposes only). For now, it only reports size and subject.</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>destruct</b>()</dt> 
<dd>Remove the information contained in the message object. This will be ignored when more than one reference to the same message object exists, because the method has the same effect as assigning &quot;undef&quot; to the variable which contains the reference. Normal garbage collection will call DESTROY() when possible. <p>This method is only provided to hide differences with messages which are located in folders: their <b>Mail::Box::Message::destruct()</b> works quite differently.</p> <p>» example: of Mail::Message destruct</p>  <pre>  my $msg = Mail::Message-&gt;read;
  $msg-&gt;destruct;
  $msg = undef;    # same
    </pre> </dd>
</dl> <h2>DETAILS</h2> <h3>Structure of a Message</h3>
<p>A MIME-compliant message is build upon two parts: the <i>header</i> and the <i>body</i>.</p>
<p><i>The header</i></p>
<p>The header is a list of fields, some spanning more than one line (<i>folded</i>) each telling something about the message. Information stored in here are for instance the sender of the message, the receivers of the message, when it was transported, how it was transported, etc. Headers can grow quite large.</p>
<p>In MailBox, each message object manages exactly one header object (a Mail::Message::Head) and one body object (a Mail::Message::Body). The header contains a list of header fields, which are represented by Mail::Message::Field objects.</p>
<p><i>The body</i></p>
<p>The body contains the &quot;payload&quot;: the data to be transferred. The data can be encoded, only accessible with a specific application, and may use some weird character-set; MailBox tries to assist you with handling these e-mails without the need to know all the details. This additional information (&quot;meta-information&quot;) about the body data is stored in the header. The header contains more information, for instance about the message transport and relations to other messages.</p> <h3>Message object implementation</h3>
<p>The general idea about the structure of a message is</p>

<pre>  Mail::Message
   |  |
   |  `-has-one--Mail::Message::Body
   |
   `----has-one--Mail::Message::Head
                   |
                   `-has-many--Mail::Message::Field
</pre>
<p>However: there are about 7 kinds of body objects, 3 kinds of headers, and 3 kinds of fields. You will usually not see too much of these variations, because they are merely created for performance reasons and can be used all in the same for normal libarary usage.</p>
<p>A multipart body is either a Mail::Message::Body::Multipart (mime type &quot;multipart/*&quot;) or a Mail::Message::Body::Nested (mime type &quot;message/rfc822&quot;). These bodies are more complex:</p>

<pre>  Mail::Message::Body::Multipart
   |
   `-has-many--Mail::Message::Part
                |  |
                |  `-has-one--Mail::Message::Body
                |
                `----has-one--Mail::Message::Head
</pre>
<p>Before you try to reconstruct multiparts or nested messages yourself, you can better take a look at Mail::Message::Construct::Rebuild.</p> <h3>Message class implementation</h3>
<p>The class structure of messages is very close to that of folders. For instance, a Mail::Box::File::Message relates to a Mail::Box::File folder.</p>
<p>As extra level of inheritance, it has a Mail::Message, which is a message without location. And there is a special case of message: Mail::Message::Part is a message encapsulated in a multipart body.</p>
<p>The message types are:</p>

<pre>  Mail::Box::Mbox::Message            Mail::Box::POP3::Message
  |  Mail::Box::Dbx::Message      Mail::Box::IMAP4::Message  |
  |  |                                                    |  |
  Mail::Box::File::Message             Mail::Box::Net::Message
          |                                      |
          |       Mail::Box::Maildir::Message    |
          |       |   Mail::Box::MH::Message     |
          |       |   |                          |
          |       Mail::Box::Dir::Message        |
          |                |                     |
          `------------.   |   .-----------------'
                       |   |   |
                    Mail::Box::Message    Mail::Message::Part
                           |                     |
                           |       .-------------'
                           |       |
                       Mail::Message
                           |
                           |
                     Mail::Reporter (general base class)
</pre>
<p>By far most folder features are implemented in Mail::Box, so available to all folder types. Sometimes, features which appear in only some of the folder types are simulated for folders that miss them, like sub-folder support for MBOX.</p>
<p>Two strange other message types are defined: the Mail::Message::Dummy, which fills holes in Mail::Box::Thread::Node lists, and a Mail::Box::Message::Destructed, this is an on purpose demolished message to reduce memory consumption.</p> <h3>Labels</h3>
<p>Labels (also named &quot;Flags&quot;) are used to indicate some special condition on the message, primary targeted on organizational issues: which messages are already read or should be deleted. There is a very strong user relation to labels.</p>
<p>The main complication is that each folder type has its own way of storing labels. To give an indication: MBOX folders use &quot;Status&quot; and &quot;X-Status&quot; header fields, MH uses a &quot;.mh-sequences&quot; file, MAILDIR encodes the flags in the message's filename, and IMAP has flags as part of the protocol.</p>
<p>Besides, some folder types can store labels with user defined names, where other lack that feature. Some folders have case-insensitive labels, other don't. Read all about the specifics in the manual page of the message type you actually have.</p>
<p><i>Predefined labels</i></p>
<p>To standardize the folder types, MailBox has defined the following labels, which can be used with the <b>label()</b> and <b>labels()</b> methods on all kinds of messages:</p>
<ul> <li>deleted <p>This message is flagged to be deleted once the folder closes. Be very careful about the concept of 'delete' in a folder context : it is only a flag, and does not involve immediate action! This means, for instance, that the memory which is used by Perl to store the message is not released immediately (see <b>destruct()</b> if you need to).</p> <p>The methods <b>delete()</b>, <b>deleted()</b>, and <b>isDeleted()</b> are only short-cuts for managing the &quot;delete&quot; label (as of MailBox 2.052).</p> </li> <li>draft <p>The user has prepared this message, but is has not been send (yet). This flag is not automatically added to a message by MailBox, and has only a meaning in user applications.</p> </li> <li>flagged <p>Messages can be <i>flagged</i> for some purpose, for instance as result of a search for spam in a folder. The <b>Mail::Box::messages()</b> method can be used to collect all these flagged messages from the folder.</p> <p>Probably it is more useful to use an understandable name (like &quot;spam&quot;) for these selections, however these self-defined labels can not stored in all folder types.</p> </li> <li>old <p>The message was already in the folder when it was opened the last time, so was not recently added to the folder. This flag will never automatically be set by MailBox, because it would probably conflict with the user's idea of what is old.</p> </li> <li>passed <p>Not often used or kept, this flag indicates that the message was bounced or forwarded to someone else.</p> </li> <li>replied <p>The user (or application) has sent a message back to the sender of the message, as response of this one. This flag is automatically set if you use <b>reply()</b>, but not with <b>forward()</b> or <b>bounce()</b>.</p> </li> <li>seen <p>When this flag is set, the receiver of the message has consumed the message. A mail user agent (MUA) will set this flag when the user has opened the message once.</p> </li>
</ul>
<p><i>Status and X-Status fields</i></p>
<p>Mbox folders have no special means of storing information about messages (except the message separator line), and therefore have to revert to adding fields to the message header when something special comes up. This feature is also enabled for POP3, although whether that works depends on the POP server.</p>
<p>All applications which can handle mbox folders support the &quot;Status&quot; and &quot;X-Status&quot; field convensions. The following encoding is used:</p>

<pre>  Flag   Field       Label
  R      Status   =&gt; seen    (Read)
  O      Status   =&gt; old     (not recent)
  A      X-Status =&gt; replied (Answered)
  F      X-Status =&gt; flagged
</pre>
<p>There is no special flag for &quot;deleted&quot;, which most other folders support: messages flagged to be deleted will never be written to a folder file when it is closed.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot include forward source as $kind.</dt> 
<dd>Unknown alternative for the forward(include). Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, &quot;ATTACH&quot;, and &quot;ENCAPSULATE&quot;. Cast by forward()</dd> 
<dt>Error: No default mailer found to send message.</dt> 
<dd>The message <b>send()</b> mechanism had not enough information to automatically find a mail transfer agent to sent this message. Specify a mailer explicitly using the &quot;via&quot; options. Cast by send()</dd> 
<dt>Error: cannot coerce a $type object into a $me object.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: cannot include reply source as $kind.</dt> 
<dd>Unknown alternative for the &quot;include&quot; option of <b>reply()</b>. Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, and &quot;ATTACH&quot;. Cast by reply()</dd> 
<dt>Error: cannot read message from a $source.</dt> 
<dd>Cast by read()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: coercion starts with some object, not '$type'.</dt> 
<dd>Cast by coerce()</dd> 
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
<dt>Error: please install Email::Simple.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: please install MIME::Entity.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: please install Mail::Internet.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: select parts via '$what'?</dt> 
<dd>Cast by parts()</dd> 
<dt>Warning: skipped unknown key '$key' in build.</dt> 
<dd>Cast by build()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
