---
title: "Mail::Server(3)"
name: "mail-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-server/"
description: "Mail::Server – Base class for email servers in MailBox"
---

<p>Mail::Server – Base class for email servers in MailBox</p> <h2>INHERITANCE</h2>
<pre> Mail::Server
   is a Mail::Reporter
 Mail::Server is extended by
   Mail::Server::IMAP4
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $server = Mail::Server::IMAP4-&gt;new($msg);
  my $server = Mail::Server::POP3-&gt;new($msg);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a place-holder, logical in the class hierarchy. On the moment, no full server has been implemented, but some parts of IMAP4 exist.</p>
<p>Servers:</p>
<dl> 
<dt>•</dt> 
<dd>Mail::Server::IMAP4 <p>Partial IMAP4 implementation.</p> </dd>
</dl>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p>  <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
