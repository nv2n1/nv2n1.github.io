---
title: "Mail::Message::Construct::Read(3)"
name: "mail-message-construct-read"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-read/"
description: "Mail::Message::Construct::Read – read a Mail::Message from a file handle"
---

<p>Mail::Message::Construct::Read – read a Mail::Message from a file handle</p> <h2>SYNOPSIS</h2>
<pre><code>  my $msg1 = Mail::Message-&gt;read(\*STDIN);
  my $msg2 = Mail::Message-&gt;read(\@lines);</code></pre><h2>DESCRIPTION</h2>
<p>When complex methods are called on a &quot;Mail::Message&quot; object, this package is autoloaded to support the reading of messages directly from any file handle.</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$class-&gt;<b>read</b>($fh|$text|\$text|\@lines, %options)</dt> 
<dd>Read a message from a $fh, $text string, reference to a text string, or an ARRAY of @lines. Most %options are passed to the <b>new()</b> of the message which is created, but a few extra are defined. <p>Please have a look at <b>build()</b> and <b>buildFromBody()</b> before thinking about this &quot;read&quot; method. Use this &quot;read&quot; only when you have a file-handle like STDIN to parse from, or some external source of message lines. When you already have a separate set of head and body lines, then &quot;read&quot; is certainly <b>not</b> your best choice.</p> <p>Some people use this method in a procmail script: the message arrives at stdin, so we only have a filehandle. In this case, you are stuck with this method. The message is preceded by a line which can be used as message separator in mbox folders. See the example how to handle that one.</p> <p>This method will remove &quot;Status&quot; and &quot;X-Status&quot; fields when they appear in the source, to avoid the risk that these fields accidentally interfere with your internal administration, which may have security implications.</p>  <pre> -Option             --Default
  body_type            undef
  parser_class         undef
  seekable             false
  strip_status_fields  true
  trusted              true
    </pre> </dd>
</dl> <dl> 
<dt>body_type =&gt; $type</dt> 
<dd>Force a body $type (any specific extension of the Mail::Message::Body class) to be used to store the message content. Multipart and nested message parts pick their own type.</dd> 
<dt>parser_class =&gt; $type</dt> 
<dd>Enforce a certain parser $type to be used, which must be an extension of the Mail::Box::Parser class otherwise taken.</dd> 
<dt>seekable =&gt; BOOLEAN</dt> 
<dd>Indicate that a seekable file-handle has been passed. In this case, we can use the Mail::Box::Parser::Perl parser which reads messages directly from the input stream.</dd> 
<dt>strip_status_fields =&gt; BOOLEAN</dt> 
<dd>Remove the &quot;Status&quot; and &quot;X-Status&quot; fields from the message after reading, to lower the risk that received messages from external sources interfere with your internal administration. If you want fields not to be stripped (you would like to disable the stripping) you probably process folders yourself, which is a Bad Thing!</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl> <p>» example:</p>

<pre>  my $msg1 = Mail::Message-&gt;read(\*STDIN);
  my $msg2 = Mail::Message-&gt;read(\@lines);
  $folder-&gt;addMessages($msg1, $msg2);
  my $msg3 = Mail::Message-&gt;read(&lt;&lt;MSG);
  Subject: hello world
  To: you@example.com
                       # warning: empty line required !!!
  Hi, greetings!
  MSG
  # procmail example
  my $fromline = &lt;STDIN&gt;;
  my $msg      = Mail::Message-&gt;read(\*STDIN);
  my $coerced  = $mboxfolder-&gt;addMessage($msg);
  $coerced-&gt;fromLine($fromline);
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot read message from a $source.</dt> 
<dd>Cast by read()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
