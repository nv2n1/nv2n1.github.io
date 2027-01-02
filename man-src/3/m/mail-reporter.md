---
title: "Mail::Reporter(3)"
name: "mail-reporter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-reporter/"
description: "Mail::Reporter – base-class and error reporter for Mail::Box"
---

<p>Mail::Reporter – base-class and error reporter for Mail::Box</p> <h2>INHERITANCE</h2>
<pre> Mail::Reporter is extended by
   HTML::FromMail
   HTML::FromMail::Format
   HTML::FromMail::Object
   Mail::Box
   Mail::Box::Collection
   Mail::Box::Identity
   Mail::Box::Locker
   Mail::Box::MH::Index
   Mail::Box::MH::Labels
   Mail::Box::Manager
   Mail::Box::Parser
   Mail::Box::Search
   Mail::Box::Thread::Manager
   Mail::Box::Thread::Node
   Mail::Message
   Mail::Message::Body
   Mail::Message::Body
   Mail::Message::Body::Delayed
   Mail::Message::Convert
   Mail::Message::Field
   Mail::Message::Field::Attribute
   Mail::Message::Head
   Mail::Message::Head::FieldGroup
   Mail::Message::TransferEnc
   Mail::Server
   Mail::Transport
</pre>  <h2>DESCRIPTION</h2>
<p>The &quot;Mail::Reporter&quot; class is the base class for all classes, except Mail::Message::Field::Fast because it would become slow... This base class is used during initiation of the objects.</p> <h2>METHODS</h2>
<p>The &quot;Mail::Reporter&quot; class is the base for nearly all other objects. It can store and report problems, and contains the general constructor <b>new()</b>.</p> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>This is the base constructor for all modules, (as long as there is no need for another base object)</dd>
</dl> <h3>Attributes</h3> <h3>Error handling</h3>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>By default, produce a nice warning if the sub-classes cannot resolve a method.</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 

</dl> <h3>Cleanup</h3>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Cleanup the object.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
