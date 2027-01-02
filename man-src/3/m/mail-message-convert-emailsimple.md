---
title: "Mail::Message::Convert::EmailSimple(3)"
name: "mail-message-convert-emailsimple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-convert-emailsimple/"
description: "Mail::Message::Convert::EmailSimple – translate Mail::Message to Email::Simple vv"
---

<p>Mail::Message::Convert::EmailSimple – translate Mail::Message to Email::Simple vv</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Convert::EmailSimple
   is a Mail::Message::Convert
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Message::Convert::EmailSimple;
  my $convert = Mail::Message::Convert::EmailSimple-&gt;new;
  my Mail::Message $msg    = Mail::Message-&gt;new;
  my Email::Simple $intern = $convert-&gt;export($msg);
  my Email::Simple $intern = Mail::Internet-&gt;new;
  my Mail::Message $msg    = $convert-&gt;from($intern);
  use Mail::Box::Manager;
  my $mgr     = Mail::Box::Manager-&gt;new;
  my $folder  = $mgr-&gt;open(folder =&gt; 'Outbox');
  $folder-&gt;addMessage($intern);</code></pre><h2>DESCRIPTION</h2>
<p>The Email::Simple class is one of the base objects used by the large set of Email* modules, which implement many e-mail needs which are also supported by MailBox. You can use this class to gradularly move from a Email* based implementation into a MailBox implementation.</p>
<p>The internals of this class are far from optimal. The conversion does work (thanks to Ricardo Signes), but is expensive in time and memory usage. It could easily be optimized.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Convert.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Convert.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Message::Convert</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Convert.</p> <h3>Converting</h3>
<p>Extends &quot;Converting&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>export</b>($message, %options)</dt> 
<dd>Returns a new Email::Simple object based on the information from a Mail::Message object. The $message specified is an instance of a Mail::Message. <p>» example:</p>  <pre>  my $convert = Mail::Message::Convert::EmailSimple-&gt;new;
  my Mail::Message  $msg   = Mail::Message-&gt;new;
  my Mail::Internet $copy  = $convert-&gt;export($msg);
    </pre> </dd> 
<dt>$obj-&gt;<b>from</b>($object, %options)</dt> 
<dd>Returns a new Mail::Message object based on the information from an Email::Simple. <p>» example:</p>  <pre>  my $convert = Mail::Message::Convert::EmailSimple-&gt;new;
  my Mail::Internet $msg  = Mail::Internet-&gt;new;
  my Mail::Message  $copy = $convert-&gt;from($msg);
    </pre> </dd> 
<dt>$obj-&gt;<b>selectedFields</b>($head)</dt> 
<dd>Inherited, see &quot;Converting&quot; in Mail::Message::Convert</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: converting from Email::Simple but got a $class.</dt> 
<dd>Cast by from()</dd> 
<dt>Error: export message must be a Mail::Message, but is a $class.</dt> 
<dd>Cast by export()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
