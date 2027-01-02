---
title: "Mail::Message::Construct::Text(3)"
name: "mail-message-construct-text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-text/"
description: "Mail::Message::Construct::Text – capture a Mail::Message as text"
---

<p>Mail::Message::Construct::Text – capture a Mail::Message as text</p> <h2>SYNOPSIS</h2>
<pre><code>  my $text = $msg-&gt;string;
  my $text = "$msg";   # via overload
  my @text = $msg-&gt;lines;
  my @text = @$lines;  # via overload
  my $fh   = $msg-&gt;file;
  my $line = &lt;$fh&gt;;
  $msg-&gt;printStructure;</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the functionality related to creating message replies.</p> <h2>METHODS</h2> <h3>The whole message as text</h3>
<dl> 
<dt>$obj-&gt;<b>file</b>()</dt> 
<dd>Returns the message as file-handle.</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Returns the whole message as set of lines. In LIST context, copies of the lines are returned. In SCALAR context, a reference to an array of lines is returned.</dd> 
<dt>$obj-&gt;<b>printStructure</b>( [$fh|undef],[$indent] )</dt> 
<dd>Print the structure of a message to the specified $fh or the selected filehandle. When explicitly &quot;undef&quot; is specified as handle, then the output will be returned as string. <p>The message's subject and the types of all composing parts are displayed.</p> <p>$indent specifies the initial indentation string: it is added in front of each line. The $indent must contain at least one white-space.</p> <p>» example:</p>  <pre>  my $msg = ...;
  $msg-&gt;printStructure(\*OUTPUT);
  $msg-&gt;printStructure;
  my $struct = $msg-&gt;printStructure(undef);
  # Possible output for one message:
  multipart/mixed: forwarded message from Pietje Puk (1550 bytes)
     text/plain (164 bytes)
     message/rfc822 (1043 bytes)
        multipart/alternative: A multipart alternative (942 bytes)
           text/plain (148 bytes, deleted)
           text/html (358 bytes)
    </pre> </dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Returns the whole message as string.</dd>
</dl> <h3>Flags</h3> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
