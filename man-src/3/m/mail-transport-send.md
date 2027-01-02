---
title: "Mail::Transport::Send(3)"
name: "mail-transport-send"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-send/"
description: "Mail::Transport::Send – send a message"
---

<p>Mail::Transport::Send – send a message</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::Send
   is a Mail::Transport
   is a Mail::Reporter
 Mail::Transport::Send is extended by
   Mail::Transport::Exim
   Mail::Transport::Mailx
   Mail::Transport::Qmail
   Mail::Transport::SMTP
   Mail::Transport::Sendmail
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $message = Mail::Message-&gt;new(...);
  # Some extensions implement sending:
  $message-&gt;send;
  $message-&gt;send(via =&gt; 'sendmail');
  my $sender = Mail::Transport::SMTP-&gt;new(...);
  $sender-&gt;send($message);</code></pre><h2>DESCRIPTION</h2>
<p>Send a message to the destinations as specified in the header. The &quot;Mail::Transport::Send&quot; module is capable of autodetecting which of the following modules work on your system; you may simply call &quot;send&quot; without &quot;via&quot; options to get a message transported.</p>
<ul> <li>Mail::Transport::Sendmail <p>Use sendmail to process and deliver the mail. This requires the &quot;sendmail&quot; program to be installed on your system. Whether this is an original sendmail, or a replacement from Postfix does matter.</p> </li> <li>Mail::Transport::Exim <p>Use &quot;exim&quot; to distribute the message.</p> </li> <li>Mail::Transport::Qmail <p>Use &quot;qmail-inject&quot; to distribute the message.</p> </li> <li>Mail::Transport::SMTP <p>In this case, Perl is handling mail transport on its own. This is less desired but more portable than sending with sendmail or qmail. The advantage is that this sender is environment independent, and easier to configure. However, there is no daemon involved which means that your program will wait until the message is delivered, and the message is lost when your program is interrupted during delivery (which may take hours to complete).</p> </li> <li>Mail::Transport::Mailx <p>Use the external &quot;mail&quot;, &quot;mailx&quot;, or &quot;Mail&quot; programs to send the message. Usually, the result is poor, because some versions of these programs do not support MIME headers. Besides, these programs are known to have exploitable security breaches.</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Defined in     --Default
  executable  Mail::Transport  undef
  hostname    Mail::Transport  'localhost'
  interval    Mail::Transport  30
  password    Mail::Transport  undef
  port        Mail::Transport  undef
  proxy       Mail::Transport  undef
  retry       Mail::Transport  &lt;unlimited&gt;
  timeout     Mail::Transport  120
  username    Mail::Transport  undef
  via         Mail::Transport  'sendmail'
    </pre> </dd>
</dl> <dl> 
<dt>executable =&gt; $file</dt> 
 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>timeout =&gt; $span</dt> 
 
<dt>username =&gt; $username</dt> 
 
<dt>via =&gt; CLASS|$name</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Transport.</p> <h3>Sending mail</h3>
<dl> 
<dt>$obj-&gt;<b>destinations</b>( $message, [$address|\@addresses] )</dt> 
<dd>Determine the destination for this message. If a valid $address is defined, this is used to overrule the addresses within the message. If the $address is &quot;undef&quot; it is ignored. It may also be an ARRAY of @addresses. <p>If no $address is specified, the message is scanned for resent groups (see <b>Mail::Message::Head::Complete::resentGroups()</b>). The addresses found in the first (is latest added) group are used. If no resent groups are found, the normal &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; lines are taken.</p> </dd> 
<dt>$obj-&gt;<b>putContent</b>($message, $fh, %options)</dt> 
<dd>Print the content of the $message to the $fh. <p>The content might not end with new-line. See <b>Mail::Message::endsOnNewline()</b></p>  <pre> -Option     --Default
  body_only    false
  undisclosed  false
    </pre> </dd>
</dl> <dl> 
<dt>body_only =&gt; BOOLEAN</dt> 
<dd>Print only the body of the message, not the whole.</dd> 
<dt>undisclosed =&gt; BOOLEAN</dt> 
<dd>Do not print the &quot;Bcc&quot; and &quot;Resent-Bcc&quot; lines. Default &quot;false&quot;, which means that they are not printed.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>send</b>($message, %options)</dt> 
<dd>Transmit the $message, which may be anything what can be coerced into a Mail::Message, so including Mail::Internet and MIME::Entity messages. It returns &quot;true&quot; when the transmission was successfully completed.  <pre> -Option  --Default
  interval  new(interval)
  retry     new(retry)
  to        undef
    </pre> </dd>
</dl> <dl> 
<dt>interval =&gt; SECONDS</dt> 
 
<dt>retry =&gt; INTEGER</dt> 
 
<dt>to =&gt; STRING</dt> 
<dd>Overrules the destination(s) of the message, which is by default taken from the (Resent-)To, (Resent-)Cc, and (Resent-)Bcc.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>trySend</b>($message, %options)</dt> 
<dd>Try to send the message. This will return &quot;true&quot; if successful, and &quot;false&quot; in case some problems where detected. The $? contains the exit status of the command which was started.</dd>
</dl> <h3>Server connection</h3>
<p>Extends &quot;Server connection&quot; in Mail::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: message has no destination.</dt> 
<dd>It was not possible to figure-out where the message is intended to go to. Cast by destinations()</dd> 
<dt>Warning: resent group does not specify a destination.</dt> 
<dd>The message which is sent is the result of a bounce (for instance created with <b>Mail::Message::bounce()</b>), and therefore starts with a &quot;Received&quot; header field. With the &quot;bounce&quot;, the new destination(s) of the message are given, which should be included as &quot;Resent-To&quot;, &quot;Resent-Cc&quot;, and &quot;Resent-Bcc&quot;. <p>The &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; header information is only used if no &quot;Received&quot; was found. That seems to be the best explanation of the RFC.</p> <p>As alternative, you may also specify the &quot;to&quot; option to some of the senders (for instance Mail::Transport::SMTP::send(to) to overrule any information found in the message itself about the destination. Cast by destinations()</p> </dd> 
<dt>Error: transporters of type $class cannot send.</dt> 
<dd>The Mail::Transport object of the specified type can not send messages, but only receive message. Cast by trySend()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Transport version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
