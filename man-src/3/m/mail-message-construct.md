---
title: "Mail::Message::Construct(3)"
name: "mail-message-construct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct/"
description: "Mail::Message::Construct – extends the functionality of a Mail::Message"
---

<p>Mail::Message::Construct – extends the functionality of a Mail::Message</p> <h2>SYNOPSIS</h2>
<pre><code>  # See Mail::Message</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the functionality related to creating message replies.</p>
<p>The following constructors are available:</p>
<dl> 
<dt>Mail::Message::Construct::Bounce</dt> 
 
<dt>Mail::Message::Construct::Build</dt> 
 
<dt>Mail::Message::Construct::Forward</dt> 
 
<dt>Mail::Message::Construct::Read</dt> 
 
<dt>Mail::Message::Construct::Rebuild</dt> 
 
<dt>Mail::Message::Construct::Reply</dt> 
 
<dt>Mail::Message::Construct::Text</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>When an unknown method is called on this message, this may mean that not all code is compiled. For performance reasons, most of the complex activities on messages are dynamically loaded from other packages. An error will be produced when loading does not help resolving the requested method. Improves base, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
