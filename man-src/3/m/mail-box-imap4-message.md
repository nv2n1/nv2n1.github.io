---
title: "Mail::Box::IMAP4::Message(3)"
name: "mail-box-imap4-message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-imap4-message/"
description: "Mail::Box::IMAP4::Message – one message on a IMAP4 server"
---

<p>Mail::Box::IMAP4::Message – one message on a IMAP4 server</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::IMAP4::Message
   is a Mail::Box::Net::Message
   is a Mail::Box::Message
   is a Mail::Message
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $folder = new Mail::Box::IMAP4 ...
  my $message = $folder-&gt;message(10);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Mail::Box::IMAP4::Message&quot; represents one message on a IMAP4 server, maintained by a Mail::Box::IMAP4 folder. Each message is stored as separate entity on the server, and maybe temporarily in your program as well.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Net::Message.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Net::Message.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Net::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option      --Defined in             --Default
  body          Mail::Message            undef
  body_type     Mail::Box::Message       Mail::Message::Body::Lines
  cache_body                             false
  cache_head                             false
  cache_labels                           false
  deleted       Mail::Message            false
  field_type    Mail::Message            undef
  folder        Mail::Box::Message       &lt;required&gt;
  head          Mail::Message            undef
  head_type     Mail::Message            Mail::Message::Head::Complete
  labels        Mail::Message            +{}
  messageId     Mail::Message            undef
  modified      Mail::Message            false
  size          Mail::Box::Message       undef
  trusted       Mail::Message            false
  unique        Mail::Box::Net::Message  &lt;unique string&gt;
  write_labels                           true
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; $object</dt> 
 
<dt>body_type =&gt; CODE|$class</dt> 
 
<dt>cache_body =&gt; BOOLEAN</dt> 
 
<dt>cache_head =&gt; BOOLEAN</dt> 
 
<dt>cache_labels =&gt; BOOLEAN</dt> 
<dd>All standard IMAP labels can be cached on the local server to improve speed. This has the same dangers as setting &quot;write_labels&quot; to &quot;false&quot;. The caching starts when the first label of the message was read.</dd> 
<dt>deleted =&gt; BOOLEAN</dt> 
 
<dt>field_type =&gt; $class</dt> 
 
<dt>folder =&gt; $folder</dt> 
 
<dt>head =&gt; $object</dt> 
 
<dt>head_type =&gt; $class</dt> 
 
<dt>labels =&gt; \@pairs|\%settings</dt> 
 
<dt>messageId =&gt; $id</dt> 
 
<dt>modified =&gt; BOOLEAN</dt> 
 
<dt>size =&gt; $bytes</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 
 
<dt>unique =&gt; STRING</dt> 
 
<dt>write_labels =&gt; BOOLEAN</dt> 
<dd>When a label is changed or its value read, using <b>label()</b>, that info should be sent to the IMAP server. But, this action could be superfluous, for instance because the label was already set or clear, and communication is expensive. On the other hand, someone else may use IMAP to make changes in the same folder, and will get the updates too late or never...</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Net::Message.</p>
<dl> 
<dt>$obj-&gt;<b>folder</b>( [$folder] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>seqnr</b>( [$integer] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>unique</b>( [STRING|undef] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Net::Message</dd>
</dl> <h3>Constructing a message</h3>
<p>Extends &quot;Constructing a message&quot; in Mail::Box::Net::Message.</p>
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
<p>Extends &quot;The message&quot; in Mail::Box::Net::Message.</p>
<dl> 
<dt>$obj-&gt;<b>container</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>copyTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>endsOnNewline</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isDummy</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isPart</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>moveTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>partNumber</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>send</b>( [$mailer], %options )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Returns the size of this message. If the message is still on the remote server, IMAP is used to ask for the size. When the message is already loaded onto the local system, the size of the parsed message is taken. These sizes can differ because the difference in line-ending representation. Improves base, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>toplevel</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>write</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd>
</dl> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Box::Net::Message.</p>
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
<p>Extends &quot;The body&quot; in Mail::Box::Net::Message.</p>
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
<p>Extends &quot;Flags&quot; in Mail::Box::Net::Message.</p>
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
<dd>With only one argument, the value related to $label is returned. With more that one argument, the list is interpreted a label-value &quot;PAIRS&quot; to be set. <p>The IMAP protocol defines its own names for the labels, which must be set immediately to inform other IMAP clients which may have the same folder open. But that can be changed with new(write_labels). Some labels are translated to the corresponding IMAP system labels. Improves base, see &quot;Flags&quot; in Mail::Message</p> </dd> 
<dt>$obj-&gt;<b>labels</b>()</dt> 
<dd>Get the names of all labels (LIST context, not efficient in IMAP4), or a reference to a hash with labels. You should only use the returned hash to read the labels, because changes made to it will not be passed to the remote server. See <b>labels()</b> to set values. Improves base, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>labelsToStatus</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>statusToLabels</b>()</dt> 
<dd>Inherited, see &quot;Flags&quot; in Mail::Message</dd>
</dl> <h3>The whole message as text</h3>
<p>Extends &quot;The whole message as text&quot; in Mail::Box::Net::Message.</p>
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
<p>Extends &quot;Internals&quot; in Mail::Box::Net::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clonedFrom</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>diskDelete</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>fetch</b>( [$info, ...] )</dt> 
<dd>Use the IMAP's &quot;UID FETCH IMAP&quot; command to get some data about this message. The $info request is passed to <b>Mail::Box::IMAP4::fetch()</b>. Without $info, &quot;ALL&quot; information is retrieved and returned as a HASH.</dd> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>loadBody</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Net::Message</dd> 
<dt>$obj-&gt;<b>readBody</b>( $parser, $head, [$bodytype] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Message</dd> 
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
<dt>$obj-&gt;<b>writeDelayed</b>($imap)</dt> 
<dd>Write all delayed information, like label changes, to the server. This is done under force, so should even be done for folders opened without write-access. This method is called indirectly by a <b>Mail::Box::write()</b> or <b>Mail::Box::close()</b>. <p>The $imap argument is a Mail::IMAPClient which has the right folder already selected.</p> <p>Writing changes to the remote folder is not without hassle: IMAP4 (or is it only Mail::IMAPClient doesn't support replacing header or body. Therefore, when either of them change, the whole message is rewritten to the server (which is supported), and the original flagged for deletion.</p> </dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Net::Message.</p>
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
<p>Extends &quot;Cleanup&quot; in Mail::Box::Net::Message.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>destruct</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box::Message</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Net::Message.</p> <h3>Structure of a Message</h3>
<p>Extends &quot;Structure of a Message&quot; in Mail::Box::Net::Message.</p> <h3>Message object implementation</h3>
<p>Extends &quot;Message object implementation&quot; in Mail::Box::Net::Message.</p> <h3>Message class implementation</h3>
<p>Extends &quot;Message class implementation&quot; in Mail::Box::Net::Message.</p> <h3>Labels</h3>
<p>Extends &quot;Labels&quot; in Mail::Box::Net::Message.</p>
<p><i>Predefined labels</i></p>
<p>Extends &quot;Predefined labels&quot; in Mail::Box::Net::Message.</p>
<p><i>Status and X-Status fields</i></p>
<p>Extends &quot;Status and X-Status fields&quot; in Mail::Box::Net::Message.</p>
<p><i>IMAP protocol flags</i></p>
<p>Labels (or flags) are known to all folder formats, but differ how they are stored. Some folder types use message header lines to keep the labels, other use a separate file. The IMAP protocol does not specify how the labels are kept on the server, but does specify how they are named.</p>
<p>The label names as defined by the IMAP protocol are standardized into the MailBox standard to hide folder differences. The following translations are always performed:</p>

<pre>  \Seen     =&gt; seen
  \Answered =&gt; replied
  \Flagged  =&gt; flagged
  \Deleted  =&gt; deleted
  \Draft    =&gt; draft
  \Recent   =&gt; NOT old
</pre>
<p>» Example: of label translations</p>

<pre>  $imap-&gt;message(3)-&gt;label(replied =&gt; 1, draft =&gt; 0);
</pre>
<p>will result in a IMAP protocol statements like</p>

<pre>  A003 STORE 4 +FLAGS (\Answered)
  A003 STORE 4 -FLAGS (\Draft)
</pre>
<p><i>Other labels</i></p>
<p>Of course, your program may be in need for more labels than those provided by the protocol. You can still use these: they stay locally (and are lost when the folder is closed). Some IMAP4 extensions permit more labels than the basic RFC, but that is not yet supported by this implementation.</p>
<p><i>Caching labels</i></p>
<p>When you ask for one or more flags of a message more than once, you may improve the overall performance by setting new(cache_labels) to &quot;YES&quot;. However, this may cause inconsistencies when multiple clients use the same folder on the IMAP server.</p>
<p>You may also delay the label updates to the server until the folder is closed (or for ever when read-only is required). When <b>Mail::Box::write()</b> or <b>Mail::Box::close()</b> is called, it is decided whether to throw all changes away or write after all.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot include forward source as $kind.</dt> 
<dd>Unknown alternative for the forward(include). Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, &quot;ATTACH&quot;, and &quot;ENCAPSULATE&quot;. Cast by forward()</dd> 
<dt>Error: No default mailer found to send message.</dt> 
<dd>The message <b>send()</b> mechanism had not enough information to automatically find a mail transfer agent to sent this message. Specify a mailer explicitly using the &quot;via&quot; options. Cast by send()</dd> 
<dt>Error: cannot coerce a $type object into a $me object.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: cannot include reply source as $kind.</dt> 
<dd>Unknown alternative for the &quot;include&quot; option of <b>reply()</b>. Valid choices are &quot;NO&quot;, &quot;INLINE&quot;, and &quot;ATTACH&quot;. Cast by reply()</dd> 
<dt>Error: cannot read message from a $source}.</dt> 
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
<dt>Error: unable to read delayed body for $msgid.</dt> 
<dd>Cast by loadBody()</dd> 
<dt>Error: unable to read delayed head for $msgid.</dt> 
<dd>Cast by loadBody()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
