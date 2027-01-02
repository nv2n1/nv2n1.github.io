---
title: "Net::Jabber::Dialback(3)"
name: "net-jabber-dialback"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-dialback/"
description: "Net::Jabber::Dialback – Jabber Dialback Module"
---

<p>Net::Jabber::Dialback – Jabber Dialback Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Dialback is a companion to the Net::Jabber::Server
  module.  It provides the user a simple interface to set and retrieve
  all parts of a Jabber Server Dialback.</code></pre><h2>DESCRIPTION</h2>
<pre>  To initialize the Dialback with a Jabber &lt;db:*/&gt; you must pass it
  the XML::Stream hash.  For example:
    my $dialback = new Net::Jabber::Dialback(%hash);
  You now have access to all of the retrieval functions available.
  To create a new message to send to the server:
    use Net::Jabber qw(Server);
    $DB = new Net::Jabber::Dialback(&quot;verify&quot;);
    $DB = new Net::Jabber::Dialback(&quot;result&quot;);
  Please see the specific documentation for Net::Jabber::Dialback::Result
  and Net::Jabber::Dialback::Verify.
  For more information about the array format being passed to the
  CallBack please read the Net::Jabber::Client documentation.
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2001 for http://jabber.org..</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
