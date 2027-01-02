---
title: "Mail::Transport::SMTP(3)"
name: "mail-transport-smtp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-smtp/"
description: "Mail::Transport::SMTP – transmit messages without external program"
---

<p>Mail::Transport::SMTP – transmit messages without external program</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::SMTP
   is a Mail::Transport::Send
   is a Mail::Transport
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $sender = Mail::Transport::SMTP-&gt;new(...);
  $sender-&gt;send($message);
  $message-&gt;send(via =&gt; 'smtp');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements transport of &quot;Mail::Message&quot; objects by negotiating to the destination host directly by using the SMTP protocol, without help of &quot;sendmail&quot;, &quot;mail&quot;, or other programs on the local host.</p>
<p><b>warning:</b> you may need to install Net::SMTPS, to get TLS support.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport::Send.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport::Send.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option       --Defined in     --Default
  esmtp_options                   {}
  executable     Mail::Transport  undef
  from                            undef
  helo                            &lt;from Net::Config&gt;
  hostname       Mail::Transport  &lt;from Net::Config&gt;
  interval       Mail::Transport  30
  password                        undef
  port           Mail::Transport  25
  proxy          Mail::Transport  &lt;from Net::Config&gt;
  retry          Mail::Transport  &lt;unlimited&gt;
  smtp_debug                      false
  timeout                         120
  username                        undef
  via            Mail::Transport  'smtp'
    </pre> </dd>
</dl> <dl> 
<dt>esmtp_options =&gt; \%opts</dt> 
<dd>[2.116] ESMTP options to pass to Net::SMTP. See the Net::SMTP documentation for full details. Options can also be passed at send time. For example: &quot;{ XVERP =&gt; 1 }&quot;</dd> 
<dt>executable =&gt; $file</dt> 
 
<dt>from =&gt; $address</dt> 
<dd>Allows a default sender $address to be specified globally. See <b>trySend()</b> for full details.</dd> 
<dt>helo =&gt; $host</dt> 
<dd>The fully qualified name of the sender's $host (your system) which is used for the greeting message to the receiver. If not specified, Net::Config or else Net::Domain are questioned to find it. When even these do not supply a valid name, the name of the domain in the &quot;From&quot; line of the message is assumed.</dd> 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
<dd>The password to be used with the &quot;username&quot; to log in to the remote server.</dd> 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>smtp_debug =&gt; BOOLEAN</dt> 
<dd>Simulate transmission: the SMTP protocol output will be sent to your screen.</dd> 
<dt>timeout =&gt; $wait</dt> 
<dd>The number of seconds to $wait for a valid response from the server before failing.</dd> 
<dt>username =&gt; $username</dt> 
<dd>Use SASL authentication to contact the remote SMTP server (RFC2554). This $username in combination with &quot;password&quot; is passed as arguments to Net::SMTP method auth. Other forms of authentication are not supported by Net::SMTP. The &quot;username&quot; can also be specified as an Authen::SASL object.</dd> 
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
<dd>Try to send the $message once. This may fail, in which case this method will return &quot;false&quot;. In list context, the reason for failure can be caught: in list context &quot;trySend&quot; will return a list of six values:  <pre>  (success, rc, rc-text, error location, quit success, accept)
    </pre> <p>Success and quit success are booleans. The error code and -text are protocol specific codes and texts. The location tells where the problem occurred.</p> <p>[3.003] the 'accept' returns the message of the <b>dataend()</b> instruction. Some servers may provide useful information in there, like an internal message registration id. For example, postfix may return &quot;2.0.0 Ok: queued as 303EA380EE&quot;. You can only use this parameter when running local delivery (which is a smart choice anyway) Improves base, see &quot;Sending mail&quot; in Mail::Transport::Send</p>  <pre> -Option       --Default
  esmtp_options  +{}
  from           &lt; &gt;
  to             []
    </pre> </dd>
</dl> <dl> 
<dt>esmtp_options =&gt; \%opts</dt> 
<dd>Additional or overridden EMSTP options. See new(esmtp_options)</dd> 
<dt>from =&gt; $address</dt> 
<dd>Your own identification. This may be fake. If not specified, it is taken from <b>Mail::Message::sender()</b>, which means the content of the &quot;Sender&quot; field of the message or the first address of the &quot;From&quot; field. This defaults to &quot;&lt; &gt;&quot;, which represents &quot;no address&quot;.</dd> 
<dt>to =&gt; $address|\@addresses</dt> 
<dd>Alternative destinations. If not specified, the &quot;To&quot;, &quot;Cc&quot; and &quot;Bcc&quot; fields of the header are used. An $address is a string or a Mail::Address object.</dd>
</dl>  <h3>Server connection</h3>
<p>Extends &quot;Server connection&quot; in Mail::Transport::Send.</p>
<dl> 
<dt>$obj-&gt;<b>contactAnyServer</b>()</dt> 
<dd>Creates the connection to the SMTP server. When more than one hostname was specified, the first which accepts a connection is taken. An IO::Socket::INET object is returned.</dd> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>tryConnectTo</b>($host, %options)</dt> 
<dd>Try to establish a connection to deliver SMTP to the specified $host. The %options are passed to the &quot;new&quot; method of Net::SMTP.</dd>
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
<dt>Error: authentication for $host failed.</dt> 
<dd>Cast by contactAnyServer()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: message has no destination.</dt> 
<dd>It was not possible to figure-out where the message is intended to go to. Cast by destinations()</dd> 
<dt>Notice: no addresses found to send the message to, no connection made.</dt> 
<dd>Cast by trySend()</dd> 
<dt>Warning: resent group does not specify a destination.</dt> 
<dd>The message which is sent is the result of a bounce (for instance created with <b>Mail::Message::bounce()</b>), and therefore starts with a &quot;Received&quot; header field. With the &quot;bounce&quot;, the new destination(s) of the message are given, which should be included as &quot;Resent-To&quot;, &quot;Resent-Cc&quot;, and &quot;Resent-Bcc&quot;. <p>The &quot;To&quot;, &quot;Cc&quot;, and &quot;Bcc&quot; header information is only used if no &quot;Received&quot; was found. That seems to be the best explanation of the RFC.</p> <p>As alternative, you may also specify the &quot;to&quot; option to some of the senders (for instance Mail::Transport::SMTP::send(to) to overrule any information found in the message itself about the destination. Cast by destinations()</p> </dd> 
<dt>Warning: use option `to' to overrule the destination: `To' refers to a field.</dt> 
<dd>Cast by trySend()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Transport version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
