---
title: "Mail::Transport::Receive(3)"
name: "mail-transport-receive"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-receive/"
description: "Mail::Transport::Receive – receive messages"
---

<p>Mail::Transport::Receive – receive messages</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::Receive
   is a Mail::Transport
   is a Mail::Reporter
 Mail::Transport::Receive is extended by
   Mail::Transport::IMAP4
   Mail::Transport::POP3
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $receiver = Mail::Transport::POP3-&gt;new(...);
  my $message = $receiver-&gt;receive($id);</code></pre><h2>DESCRIPTION</h2>
<p>Each object which extends Mail::Transport::Receive implement a protocol which can get messages into your application. The internals of each implementation can differ quite a lot, so have a look at each separate manual page as well.</p>
<p>Current message receivers:</p>
<dl> 
<dt>•</dt> 
<dd>Mail::Transport::POP3 <p>Implements the POP3 protocol. See also Mail::Box::POP3.</p> </dd>
</dl>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Transport</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Transport.</p> <h3>Receiving mail</h3>
<dl> 
<dt>$obj-&gt;<b>receive</b>( [$unique_message_id] )</dt> 
<dd>Receive one message from the remote server. Some receivers will provide the next message automatically, other are random access and use the specified ID.</dd>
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
