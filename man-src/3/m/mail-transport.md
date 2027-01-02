---
title: "Mail::Transport(3)"
name: "mail-transport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport/"
description: "Mail::Transport – use Mail Transfer Agents (MTAs)"
---

<p>Mail::Transport – use Mail Transfer Agents (MTAs)</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport
   is a Mail::Reporter
 Mail::Transport is extended by
   Mail::Transport::Receive
   Mail::Transport::Send
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $message = Mail::Message-&gt;new(...);
  # Some extensions implement sending:
  $message-&gt;send;
  $message-&gt;send(via =&gt; 'sendmail');
  my $sender = Mail::Transport::SMTP-&gt;new(...);
  $sender-&gt;send($message);
  # Some extensions implement receiving:
  my $receiver = Mail::Transport::POP3-&gt;new(...);
  $message = $receiver-&gt;receive;</code></pre><h2>DESCRIPTION</h2>
<p>Objects which extend &quot;Mail::Transport&quot; implement sending and/or receiving of messages, using various protocols.</p>
<p><b>Be aware:</b> This module versions 4.00 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read <i>https://github.com/markov2/perl5-Mail-Box/wiki/</i> <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>Mail::Transport::Send extends this class, and offers general functionality for send protocols, like SMTP. Mail::Transport::Receive also extends this class, and offers receive method. Some transport protocols will implement both sending and receiving.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Default
  executable  undef
  hostname    'localhost'
  interval    30
  password    undef
  port        undef
  proxy       undef
  retry       &lt;unlimited&gt;
  timeout     120
  username    undef
  via         'sendmail'
    </pre> </dd>
</dl> <dl> 
<dt>executable =&gt; $file</dt> 
<dd>If you specify an executable, the module does not need to search the system directories to figure-out where the client lives. Using this decreases the flexible usage of your program: moving your program to other systems may involve changing the path to the executable, which otherwise would work auto-detect and unmodified.</dd> 
<dt>hostname =&gt; $host|\@hosts</dt> 
<dd>The $host on which the server runs. Some protocols accept an ARRAY of alternatives for this option.</dd> 
<dt>interval =&gt; $span</dt> 
<dd>The time $span between tries to contact the remote server for sending or receiving a message in seconds. This number must be larger than 0.</dd> 
<dt>password =&gt; $password</dt> 
<dd>Some protocols require a $password to be given, usually in combination with a password.</dd> 
<dt>port =&gt; $port</dt> 
<dd>The $port number behind which the service is hiding on the remote server.</dd> 
<dt>proxy =&gt; $path</dt> 
<dd>The name of the proxy software (the protocol handler). This must be the name (preferable the absolute $path) of your mail delivery software.</dd> 
<dt>retry =&gt; $count|undef</dt> 
<dd>The number of retries before the sending will fail. If &quot;undef&quot;, the number of retries is unlimited.</dd> 
<dt>timeout =&gt; $span</dt> 
<dd>The maximim seconds to wait for establishing the connection to a remote server.</dd> 
<dt>username =&gt; $username</dt> 
<dd>Some protocols require a user to login.</dd> 
<dt>via =&gt; CLASS|$name</dt> 
<dd>Which CLASS (extending &quot;Mail::Transport&quot;) will transport the data. Some predefined names avoid long class names: &quot;mail&quot; and &quot;mailx&quot; are handled by the Mail::Transport::Mailx module, &quot;sendmail&quot; and &quot;postfix&quot; belong to Mail::Transport::Sendmail, and &quot;smtp&quot; is implemented in Mail::Transport::SMTP. <p>The &quot;pop&quot; or &quot;pop3&quot; protocol implementation can be found distribution Mail::Transport::POP3. For &quot;imap&quot; or &quot;imap4&quot;, install Mail::Transport::IMAP4.</p> </dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>Server connection</h3>
<dl> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Look for a binary with the specified $name in the directories which are defined to be safe. The list of standard directories is followed by the optional @directories. The full pathname is returned. <p>You may specify new(proxy), which specifies the absolute name of the binary to be used.</p> </dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Returns the hostname, port number, username and password to be used to establish the connection to the server for sending or receiving mail.</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Returns the retry interval, retry count, and timeout for the connection.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Avoid program abuse: specify an absolute path for $program.</dt> 
<dd>Specifying explicit locations for executables of email transfer agents should only be done with absolute file names, to avoid various pontential security problems. Cast by new()</dd> 
<dt>Error: Executable $program does not exist.</dt> 
<dd>The explicitly indicated mail transfer agent does not exists. The normal settings are used to find the correct location. Cast by new()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Transport version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
