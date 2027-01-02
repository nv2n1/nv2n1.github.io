---
title: "Mail::Server::IMAP4(3)"
name: "mail-server-imap4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-server-imap4/"
description: "Mail::Server::IMAP4 – IMAP4 server implementation (not completed)"
---

<p>Mail::Server::IMAP4 – IMAP4 server implementation (not completed)</p> <h2>INHERITANCE</h2>
<pre> Mail::Server::IMAP4
   is a Mail::Server
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  !!!Partially implemented!!!!
  my $server = Mail::Server::IMAP4-&gt;new($msg);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a place-holder, which can be used to grow code which is needed to implement a full IMAP4 server.</p>
<p>Although the server is not implemented, parts of this server are already available.</p>
<ul> <li>Mail::Server::IMAP4::Fetch <p>used to capture &quot;FETCH&quot; related information from a message, and produce server-side FETCH answers.</p> </li> <li>Mail::Server::IMAP4::List <p>produce LIST responses about existing folders. This works in combination with a Mail::Box::Manage::User object.</p> </li> <li>Mail::Server::IMAP4::Search <p>the SEARCH request. Not implemented yet... looking for a volunteer.</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Server.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Server.</p> <h2>DETAILS</h2>
<p>See</p>
<dl> 
<dt>RFC2060: &quot;Internet Message Access Protocol IMAP4v1&quot;</dt> 

</dl>
<p>Extends &quot;DETAILS&quot; in Mail::Server.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
