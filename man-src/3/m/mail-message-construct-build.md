---
title: "Mail::Message::Construct::Build(3)"
name: "mail-message-construct-build"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-build/"
description: "Mail::Message::Construct::Build – building a Mail::Message from components"
---

<p>Mail::Message::Construct::Build – building a Mail::Message from components</p> <h2>SYNOPSIS</h2>
<pre><code>  my $msg1 = Mail::Message-&gt;build(
    From =&gt; 'me',
    data =&gt; "only two\nlines\n",
  );
  my $msg2 = Mail::Message-&gt;buildFromBody($body);
  Mail::Message-&gt;build(
    From     =&gt; 'me@myhost.com',
    To       =&gt; 'you@yourhost.com',
    Subject  =&gt; "Read our folder!",
    data     =&gt; \@lines,
    file     =&gt; 'folder.pdf',
  )-&gt;send(via =&gt; 'postfix');</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the building of messages from various simpler components.</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$class-&gt;<b>build</b>( [$message|$part|$body], @fields, %options )</dt> 
<dd>Simplified message object builder. In case a $message or message $part is specified, a new message is created with the same body to start with, but new headers. A $body may be specified as well. However, there are more ways to add data simply. <p>You may pass @fields as objects, even mixed with option PAIRS. The fields will be transmitted in the order they were created, so that might be needed.</p> <p>In the %options LIST of paris, all keys which start with a capital are used as header-lines. Lower-cased fields are used for other purposes as listed below. Each field may be used more than once. Pairs where the value is &quot;undef&quot; are ignored.</p> <p>If more than one &quot;data&quot;, &quot;file&quot;, and &quot;attach&quot; is specified, a multi-parted message is created. Some &quot;Content-*&quot; fields are treated separately: to enforce the content lines of the produced message body <b>after</b> it has been created. For instance, to explicitly state that you wish a &quot;multipart/alternative&quot; in stead of the default &quot;multipart/mixed&quot;. If you wish to specify the type per datum, you need to start playing with Mail::Message::Body objects yourself.</p> <p>This &quot;build&quot; method will use <b>buildFromBody()</b> when the body object has been constructed. Together, they produce your message.</p>  <pre> -Option--Default
  attach  undef
  data    undef
  file    undef
  files   [ ]
  head    undef
    </pre> </dd>
</dl> <dl> 
<dt>attach =&gt; $body|$part|$message|\@attach</dt> 
<dd>One attachment to the message. Each attachment can be full $message, a $part, or a $body. Any $message will get encapsulated into a &quot;message/rfc822&quot; body. You can specify many items (may be of different types) at once.  <pre>  attach =&gt; $folder-&gt;message(3)-&gt;decoded  # body
  attach =&gt; $folder-&gt;message(3)           # message
  attach =&gt; [ $msg1, $msg2-&gt;part(6), $msg3-&gt;body ];
    </pre> </dd> 
<dt>data =&gt; $text|\@lines</dt> 
<dd>The $text for one part, specified as one string, or an ARRAY of @lines. Each line, including the last, must be terminated by a newline. This argument is passed to Mail::Message::Body::new(data) to construct one.  <pre>  data =&gt; [ &quot;line 1\n&quot;, &quot;line 2\n&quot; ] # array of lines
  data =&gt; &lt;&lt;'TEXT'                   # string
 line 1
 line 2
 TEXT
    </pre> </dd> 
<dt>file =&gt; $file|$fh|$io|\@files</dt> 
<dd>Create a body where the data is read from the specified $file by name, filehandle $fh, or $io object of type IO::Handle. Also this body is used to create a Mail::Message::Body. [2.119] You may even pass more than one file at once: 'file' and 'files' option are equivalent.  <pre>  my $in = IO::File-&gt;new('/etc/passwd', 'r');
  file  =&gt; 'picture.jpg'              # filename
  file  =&gt; $fh                        # IO::File or GLOB
  files =&gt; [ 'picture.jpg', $fh ]
    </pre> </dd> 
<dt>files =&gt; \@files</dt> 
<dd>Alias for option &quot;file&quot;.</dd> 
<dt>head =&gt; $head</dt> 
<dd>Start with a prepared header, otherwise one is created.</dd>
</dl> <p>» example:</p>

<pre>  my $msg = Mail::Message-&gt;build(
    From    =&gt; 'me@home.nl',
    To      =&gt; Mail::Address-&gt;new('your name', 'you@yourplace.aq'),
    Cc      =&gt; 'everyone@example.com',
    Subject =&gt; &quot;Let's talk&quot;,,
    $other_message-&gt;get('Bcc'),
    data   =&gt; [ &quot;This is\n&quot;, &quot;the first part of\n&quot;, &quot;the message\n&quot; ],
    file   =&gt; 'myself.gif',
    file   =&gt; 'you.jpg',
    attach =&gt; $signature,
  );
  my $msg = Mail::Message-&gt;build(
    To     =&gt; 'you',
    'Content-Type' =&gt; 'text/html',
    data   =&gt; &quot;&lt;html&gt;&lt;/html&gt;&quot;,
  );
</pre> <dl> 
<dt>$class-&gt;<b>buildFromBody</b>($body, [$head], $headers)</dt> 
<dd>Shape a message around a $body. Bodies have information about their content in them, which is used to construct a header for the message. You may specify a $head object which is pre-initialized, or one is created for you (also when $head is &quot;undef&quot;). Next to that, more $headers can be specified which are stored in that header. <p>Header fields are added in order, and before the header lines as defined by the body are taken. They may be supplied as key-value pairs or Mail::Message::Field objects. In case of a key-value pair, the field's name is to be used as key and the value is a string, address (Mail::Address object), or array of addresses.</p> <p>A &quot;Date&quot;, &quot;Message-Id&quot;, and &quot;MIME-Version&quot; field are added unless supplied.</p> <p>» example:</p>  <pre>  my $type = Mail::Message::Field-&gt;new('Content-Type', 'text/html',
    'charset=&quot;us-ascii&quot;');
  my @to   = (
    Mail::Address-&gt;new('Your name', 'you@example.com'),
    'world@example.info',
  );
  my $msg  = Mail::Message-&gt;buildFromBody($body,
    From =&gt; 'me@example.nl',
    To   =&gt; \@to,
    $type,
  );
    </pre> </dd>
</dl> <h2>DETAILS</h2> <h3>Building a message</h3>
<p><i>Rapid building</i></p>
<p>Most messages you need to construct are relatively simple. MailBox tries to keep the message content immutable: only the administration around the message may change. Therefore: the only way to create a message is by specifying all content and header fields in one method call.</p>
<p><i>Compared to </i><b><i>MIME::Entity::build()</i></b></p>
<p>The &quot;build&quot; method in MailBox is modelled after the &quot;build&quot; method as provided by MIMETools, but with a few simplifications:</p>
<ul> <li>When a keys starts with a capital, than it is always a header field</li> <li>When a keys is lower-cased, it is always something else</li> <li>You use the real field-names, not abbreviations</li> <li>All field names are accepted</li> <li>You may specify field objects between key-value pairs</li> <li>A lot of facts are auto-detected, like content-type and encoding</li> <li>You can create a multipart at once</li>
</ul>
<p>Hum, reading the list above... what is equivalent? MIME::Entity is not that simple after all! Let's look at an example from MIME::Entity's manual page:</p>

<pre>  ### Create the top-level, and set up the mail headers:
  $top = MIME::Entity-&gt;build(
    Type     =&gt; &quot;multipart/mixed&quot;,
    From     =&gt; 'me@myhost.com',
    To       =&gt; 'you@yourhost.com',
    Subject  =&gt; &quot;Hello, nurse!&quot;,
  );
  ### Attachment #1: a simple text document:
  $top-&gt;attach(Path=&gt;&quot;./testin/short.txt&quot;);
  ### Attachment #2: a GIF file:
  $top-&gt;attach(
    Path        =&gt; &quot;./docs/mime-sm.gif&quot;,
    Type        =&gt; &quot;image/gif&quot;,
    Encoding    =&gt; &quot;base64&quot;,
  );
  ### Attachment #3: text we'll create with text we have on-hand:
  $top-&gt;attach(Data =&gt; $contents);
</pre>
<p>The MailBox equivalent could be</p>

<pre>  my $msg = Mail::Message-&gt;build(
    From     =&gt; 'me@myhost.com',
    To       =&gt; 'you@yourhost.com',
    Subject  =&gt; &quot;Hello, nurse!&quot;,
    file     =&gt; &quot;./testin/short.txt&quot;,
    file     =&gt; &quot;./docs/mime-sm.gif&quot;,
    data     =&gt; $contents,
  );
</pre>
<p>One of the simplifications is that MIME::Types is used to lookup the right content type and optimal transfer encoding based on MIME::Types knowledge. Suitable values for Content-Disposition and such fields are added as well.</p>
<p><i>build, starting with nothing</i></p>
<p>See <b>build()</b>.</p>
<p><i>buildFromBody, body becomes message</i></p>
<p>See <b>buildFromBody()</b>.</p>
<p><i>The Content-* fields</i></p>
<p>The various &quot;Content-*&quot; fields are not as harmless as they look. For instance, the &quot;Content-Type&quot; field will have an effect on the default transfer encoding.</p>
<p>When a message is built this way:</p>

<pre>  my $msg = Mail::Message-&gt;build(
    'Content-Type' =&gt; 'video/mpeg3',
    'Content-Transfer-Encoding' =&gt; 'base64',
    'Content-Disposition' =&gt; 'attachment',
    file =&gt; '/etc/passwd',
  );
</pre>
<p>then first a &quot;text/plain&quot; body is constructed (MIME::Types does not find an extension on the filename so defaults to &quot;text/plain&quot;), with no encoding. Only when that body is ready, the new type and requested encodings are set. The content of the body will get base64 encoded, because it is requested that way.</p>
<p>What basically happens is this:</p>

<pre>  my $head = ...other header lines...;
  my $body = Mail::Message::Body::Lines-&gt;new(file =&gt; '/etc/passwd');
  $body-&gt;type('video/mpeg3');
  $body-&gt;transferEncoding('base64');
  $body-&gt;disposition('attachment');
  my $msg  = Mail::Message-&gt;buildFromBody($body, $head);
</pre>
<p>A safer way to construct the message is:</p>

<pre>  my $body = Mail::Message::Body::Lines-&gt;new(
    file              =&gt; '/etc/passwd',
    mime_type         =&gt; 'video/mpeg3',
    transfer_encoding =&gt; 'base64',
    disposition       =&gt; 'attachment',
  );
  my $msg  = Mail::Message-&gt;buildFromBody(
    $body,
    ...other header lines...
  );
</pre>
<p>In the latter program, you will immediately start with a body of the right type.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: only <b>build()</b> Mail::Message's; they are not in a folder yet.</dt> 
<dd>You may wish to construct a message to be stored in a some kind of folder, but you need to do that in two steps. First, create a normal Mail::Message, and then add it to the folder. During this <b>Mail::Box::addMessage()</b> process, the message will get <b>coerce()</b>-d into the right message type, adding storage information and the like. Cast by build()</dd> 
<dt>Warning: skipped unknown key '$key' in build.</dt> 
<dd>Cast by build()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
