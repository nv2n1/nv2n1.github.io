---
title: "Mail::Transport::Sendmail(3)"
name: "mail-transport-sendmail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-sendmail/"
description: "Mail::Transport::Sendmail – transmit messages using external Sendmail program"
---

<p>Mail::Transport::Sendmail – transmit messages using external Sendmail program</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::Sendmail
   is a Mail::Transport::Send
   is a Mail::Transport
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $sender = Mail::Transport::Sendmail-&gt;new(...);
  $sender-&gt;send($message);</code></pre><h2>DESCRIPTION</h2>
<p>Implements mail transport using the external 'Sendmail' program. When instantiated, the mailer will look for the binary in specific system directories, and the first version found is taken.</p>
<p>Some people use Postfix as MTA. Postfix can be installed as replacement for Sendmail: is provides a program with the same name and options. So, this module supports postfix as well.</p>
<p><b>WARNING:</b> When you do bulk email sending with local delivery via Postfix, you can probably better use the SMTP backend to connect to postfix. The &quot;sendmail&quot; command delivers to &quot;maildrop&quot;. From &quot;maildrop&quot;, the &quot;pickupd&quot; will only sequentially insert messages into &quot;cleanup&quot;. That process can take considerable elapse time. Directly inserting via &quot;smtpd&quot; will parallellize the cleanup process.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport::Send.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport::Send.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option          --Defined in     --Default
  executable        Mail::Transport  undef
  hostname          Mail::Transport  'localhost'
  interval          Mail::Transport  30
  password          Mail::Transport  undef
  port              Mail::Transport  undef
  proxy             Mail::Transport  undef
  retry             Mail::Transport  &lt;unlimited&gt;
  sendmail_options                   []
  timeout           Mail::Transport  120
  username          Mail::Transport  undef
  via               Mail::Transport  'sendmail'
    </pre> </dd>
</dl> <dl> 
<dt>executable =&gt; $file</dt> 
 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>sendmail_options =&gt; ARRAY</dt> 
<dd>Add to the command-line of the started sendmail MTU a list of separate words. So say &quot; [ '-f', $file ] &quot; and not &quot; [ &quot;-f $file&quot; ] &quot;, because the latter will be taken by sendmail as one word only.</dd> 
<dt>timeout =&gt; $span</dt> 
 
<dt>username =&gt; $username</dt> 
 
<dt>via =&gt; CLASS|$name</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Transport::Send.</p> <h3>Sending mail</h3>
<p>Extends &quot;Sending mail&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$obj-&gt;<b>destinations</b>( $message, [$address|\@addresses] )</dt> 
<dd>Inherited, see &quot;Sending mail&quot; in Mail::Transport::Send</dd> 
<dt>$obj-&gt;<b>putContent</b>($message, $fh, %options)</dt> 
<dd>Inherited, see &quot;Sending mail&quot; in Mail::Transport::Send</dd> 
<dt>$obj-&gt;<b>send</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Sending mail&quot; in Mail::Transport::Send</dd> 
<dt>$obj-&gt;<b>trySend</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Sending mail&quot; in Mail::Transport::Send  <pre> -Option          --Default
  sendmail_options  undef
    </pre> </dd>
</dl> <dl> 
<dt>sendmail_options =&gt; ARRAY</dt> 

</dl>  <h3>Server connection</h3>
<p>Extends &quot;Server connection&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Errors when closing sendmail mailer $program: $!</dt> 
<dd>The was no problem starting the sendmail mail transfer agent, but for some specific reason the message could not be handled correctly. Cast by trySend()</dd> 
<dt>Fault: cannot open pipe to $program: $!</dt> 
<dd>Cast by trySend()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: message has no destination.</dt> 
<dd>It was not possible to figure-out where the message is intended to go to. Cast by destinations()</dd> 
<dt>Warning: resent group does not specify a destination.</dt> 
<dd>The message which is sent is the result of a bounce (for instance created with <b>Mail::Message::bounce()</b>), and therefore starts with a &quot;Received&quot; header field. With the &quot;bounce&quot;, the new destination(s) of the message are given, which should be included as &quot;Resent-To&quot;, &quot;Resent-Cc&quot;, and &quot;Resent-Bcc&quot;. <p>The &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; header information is only used if no &quot;Received&quot; was found. That seems to be the best explanation of the RFC.</p> <p>As alternative, you may also specify the &quot;to&quot; option to some of the senders (for instance Mail::Transport::SMTP::send(to) to overrule any information found in the message itself about the destination. Cast by destinations()</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Transport version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
