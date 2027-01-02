---
title: "Mail::Transport::Mailx(3)"
name: "mail-transport-mailx"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-mailx/"
description: "Mail::Transport::Mailx – transmit messages using external mailx program"
---

<p>Mail::Transport::Mailx – transmit messages using external mailx program</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::Mailx
   is a Mail::Transport::Send
   is a Mail::Transport
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $sender = Mail::Transport::Mailx-&gt;new(...);
  $sender-&gt;send($message);</code></pre><h2>DESCRIPTION</h2>
<p>Implements mail transport using the external programs 'mailx', &quot;Mail&quot;, or 'mail'. When instantiated, the mailer will look for any of these binaries in specific system directories, and the first program found is taken.</p>
<p><b>WARNING: There are many security issues with mail and mailx. DO NOT USE</b> <b>these commands to send messages which contains data derived from any</b> <b>external source!!!</b></p>
<p>Under Linux, freebsd, and bsdos the &quot;mail&quot;, &quot;Mail&quot;, and &quot;mailx&quot; names are just links to the same binary. The implementation is very primitive, pre-MIME standard, what may cause many headers to be lost. For these platforms (and probably for other platforms as well), you can better not use this transport mechanism.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport::Send.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport::Send.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport::Send.</p>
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
  style                        &lt;autodetect&gt;
  timeout     Mail::Transport  120
  username    Mail::Transport  undef
  via         Mail::Transport  'mailx'
    </pre> </dd>
</dl> <dl> 
<dt>executable =&gt; $file</dt> 
 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>style =&gt; 'BSD'|'RFC822'</dt> 
<dd>There are two version of the &quot;mail&quot; program. The newest accepts RFC822 messages, and automagically collect information about where the message is to be send to. The BSD style mail command predates MIME, and expects lines which start with a '~' (tilde) to specify destinations and such. This field is autodetect, however on some platforms both versions of &quot;mail&quot; can live (like various Linux distributions).</dd> 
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
<dd>Inherited, see &quot;Sending mail&quot; in Mail::Transport::Send</dd>
</dl> <h3>Server connection</h3>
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
<dt>Error: cannot find binary of mailx.</dt> 
<dd>Cast by new()</dd> 
<dt>Fault: cannot open pipe to $program: $!</dt> 
<dd>Cast by trySend()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: message has no destination.</dt> 
<dd>It was not possible to figure-out where the message is intended to go to. Cast by destinations()</dd> 
<dt>Warning: resent group does not specify a destination.</dt> 
<dd>The message which is sent is the result of a bounce (for instance created with <b>Mail::Message::bounce()</b>), and therefore starts with a &quot;Received&quot; header field. With the &quot;bounce&quot;, the new destination(s) of the message are given, which should be included as &quot;Resent-To&quot;, &quot;Resent-Cc&quot;, and &quot;Resent-Bcc&quot;. <p>The &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; header information is only used if no &quot;Received&quot; was found. That seems to be the best explanation of the RFC.</p> <p>As alternative, you may also specify the &quot;to&quot; option to some of the senders (for instance Mail::Transport::SMTP::send(to) to overrule any information found in the message itself about the destination. Cast by destinations()</p> </dd> 
<dt>Fault: sending via mailx mailer $program failed: $!</dt> 
<dd>Mailx (in some shape: there are many different implementations) did start accepting messages, but did not succeed sending it. Cast by trySend()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Transport version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
