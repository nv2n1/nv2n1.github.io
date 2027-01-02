---
title: "Mail::Box::Maildir::Message(3)"
name: "mail-box-maildir-message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-maildir-message/"
description: "Mail::Box::Maildir::Message – one message in a Maildir folder"
---

<p>Mail::Box::Maildir::Message – one message in a Maildir folder</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Maildir::Message
   is a Mail::Box::Dir::Message
   is a Mail::Box::Message
   is a Mail::Message
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $folder  = Mail::Box::Maildir-&gt;new(...);
  my $message = $folder-&gt;message(10);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Mail::Box::Maildir::Message&quot; represents one message in an Mail::Box::Maildir folder. Each message is stored in a separate file.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Dir::Message.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Dir::Message.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Dir::Message.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Box::Dir::Message</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Dir::Message.</p>
<dl> 
<dt>$obj-&gt;<b>bodyType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>fieldType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>filename</b>( [$filename] )</dt> 
<dd>Returns the current filename for this message. If the $filename argument is specified, a new filename will be set. For maildir messages this means that modifications are immediately performed: there will be a rename (move) from the old name to the new name. Labels may change within in the message object as well. Improves base, see &quot;Attributes&quot; in Mail::Box::Dir::Message</dd> 
<dt>$obj-&gt;<b>fixHeader</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Dir::Message</dd> 
<dt>$obj-&gt;<b>folder</b>( [$folder] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>headType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>seqnr</b>( [$integer] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Message</dd>
</dl> <h3>Constructing a message</h3>
<p>Extends &quot;Constructing a message&quot; in Mail::Box::Dir::Message.</p>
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
<p>Extends &quot;The message&quot; in Mail::Box::Dir::Message.</p>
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
<dt>$obj-&gt;<b>moveTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>partNumber</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>send</b>( [$mailer], %options )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>toplevel</b>()</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>write</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The message&quot; in Mail::Message</dd>
</dl> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Box::Dir::Message.</p>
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
<dd>The filename of a &quot;Mail::Box::Maildir::Message&quot; contains a timestamp. This is a wild guess about the actual time of sending of the message: it is the time of receipt which may be seconds to hours off. But is still a good guess... When the message header is not parsed, then this date is used. Improves base, see &quot;The header&quot; in Mail::Message</dd> 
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
<p>Extends &quot;The body&quot; in Mail::Box::Dir::Message.</p>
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
<p>Extends &quot;Flags&quot; in Mail::Box::Dir::Message.</p>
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
<p>Extends &quot;The whole message as text&quot; in Mail::Box::Dir::Message.</p>
<dl> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>printStructure</b>( [$fh|undef],[$indent] )</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Inherited, see &quot;The whole message as text&quot; in Mail::Message::Construct::Text</dd>
</dl> <h3>Labels</h3>
<dl> 
<dt>$obj-&gt;<b>labelsToFilename</b>()</dt> 
<dd>When the labels on a message change, this may implicate a change in the message's filename. The change will take place immediately. The new filename (which may be the same as the old filename) is returned. &quot;undef&quot; is returned when the rename is required but fails.</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box::Dir::Message.</p>
<dl> 
<dt>$obj-&gt;<b>accept</b>( [BOOLEAN] )</dt> 
<dd>Accept a message for the folder. This will move it from the &quot;new&quot; or &quot;tmp&quot; sub-directories into the &quot;cur&quot; sub-directory (or back when the &quot;BOOLEAN&quot; is &quot;false&quot;). When you accept an already accepted message, nothing will happen.</dd> 
<dt>$obj-&gt;<b>clonedFrom</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$class-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>create</b>($filename)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir::Message</dd> 
<dt>$obj-&gt;<b>diskDelete</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Message</dd> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message</dd> 
<dt>$obj-&gt;<b>loadBody</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir::Message</dd> 
<dt>$obj-&gt;<b>loadHead</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir::Message</dd> 
<dt>$obj-&gt;<b>parser</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir::Message</dd> 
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
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Dir::Message.</p>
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
<p>Extends &quot;Cleanup&quot; in Mail::Box::Dir::Message.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>destruct</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box::Message</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Dir::Message.</p> <h3>Structure of a Message</h3>
<p>Extends &quot;Structure of a Message&quot; in Mail::Box::Dir::Message.</p> <h3>Message object implementation</h3>
<p>Extends &quot;Message object implementation&quot; in Mail::Box::Dir::Message.</p> <h3>Message class implementation</h3>
<p>Extends &quot;Message class implementation&quot; in Mail::Box::Dir::Message.</p> <h3>Labels</h3>
<p>Extends &quot;Labels&quot; in Mail::Box::Dir::Message.</p>
<p><i>Predefined labels</i></p>
<p>Extends &quot;Predefined labels&quot; in Mail::Box::Dir::Message.</p>
<p><i>Status and X-Status fields</i></p>
<p>Extends &quot;Status and X-Status fields&quot; in Mail::Box::Dir::Message.</p>
<p><i>Flags in filename</i></p>
<p>When new messages arrive on system and have to be stored in a maildir folder, they are put in the &quot;new&quot; sub-directory of the folder (first created in the &quot;tmp&quot; sub-directory and then immediately moved to &quot;new&quot;). The following information was found at &lt;https://cr.yp.to/proto/maildir.html&gt;.</p>
<p>Each message is written in a separate file. The filename is constructed from the time-of-arrival, a hostname, an unique component, a syntax marker, and flags. For example &quot;1014220791.meteor.42:2,DF&quot;. The filename must match:</p>

<pre>  my ($time, $unique, $hostname, $info) =
     $filename =~ m!^(\d+)\.(.*)\.(\w+)(\:.*)?$!;
  my ($semantics, $flags) =
     $info =~ m!([12])\,([DFPRST]*)$!;
  my @flags = split //, $flags;
</pre>
<p>When an application opens the folder, there may be messages in &quot;new&quot; which are new arival, and messages in &quot;cur&quot;. The latter are labeled &quot;accepted&quot;. To move a message from &quot;new&quot; to &quot;cur&quot;, you have two options with the same effect:</p>

<pre>  $msg-&gt;accept;
  $msg-&gt;label(accept =&gt; 1);
</pre>
<p>See <b>accept()</b>, <b>label()</b>, Mail::Box::Maildir::new(accept_new), and <b>Mail::Box::Maildir::acceptMessages()</b></p>
<p>The messages are moved, and their name is immediately extended with flags. An example:</p>

<pre>  new/897979431.meteor.42      may become
  cur/897979431.meteor.42:2,FS
</pre>
<p>The added characters ':2,' refer to the &quot;second state of processing&quot;, where the message has been inspected. And the characters (which should be in alphabetic order) mean</p>

<pre>  D      =&gt; draft
  F      =&gt; flagged
  R      =&gt; replied  (answered)
  S      =&gt; seen
  T      =&gt; deleted  (tagged for deletion)
</pre>
<p>Some maildir clients support</p>

<pre>  P      =&gt; passed   (resent/forwarded/bounced to someone else)
</pre>
<p>The flags will immediately change when <b>label()</b> or <b>delete()</b> is used, which differs from other message implementations: maildir is stateless, and should not break when applications crash.</p> <h2>DIAGNOSTICS</h2>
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
<dt>Fault: cannot rename file $from to $to: $!</dt> 
<dd>Cast by filename()</dd> 
<dt>Fault: cannot rename file $from to $to: $!</dt> 
<dd>Cast by labelsToFilename()</dd> 
<dt>Fault: cannot write message to $file: $!</dt> 
<dd>When a modified or new message is written to disk, it is first written to a temporary file in the folder directory. For some reason, it is impossible to create this file. Cast by create()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: coercion starts with some object, not '$type'.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Fault: failed to rename file $from to $to: $!</dt> 
<dd>When a modified or new message is written to disk, it is first written to a temporary file in the folder directory. Then, the new file is moved to replace the existing file. Apparently, the latter fails. Cast by create()</dd> 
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
<dt>Error: unable to read delayed body for message $msgid.</dt> 
<dd>For some reason, the header of the message could be read, but the body cannot. Probably the file has disappeared or the permissions were changed during the progress of the program. Cast by loadBody()</dd> 
<dt>Error: unable to read delayed head for message $msgid.</dt> 
<dd>Mail::Box tries to be <i>lazy</i> with respect to parsing messages. When a directory organized folder is opened, only the filenames of messages are collected. At first use, the messages are read from their file. Apperently, a message is used for the first time here, but has disappeared or is unreadible for some other reason. Cast by loadBody()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
