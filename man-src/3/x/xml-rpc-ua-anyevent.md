---
title: "XML::RPC::UA::AnyEvent(3)"
name: "xml-rpc-ua-anyevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-ua-anyevent/"
description: "XML::RPC::UA::AnyEvent – XML::RPC useragent, using AnyEvent::HTTP"
---

<p>XML::RPC::UA::AnyEvent – XML::RPC useragent, using AnyEvent::HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::RPC::Fast;
    use XML::RPC::UA::AnyEvent;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        $uri,
        ua =&gt; XML::RPC::UA::AnyEvent-&gt;new(
            ua      =&gt; 'YourApp/0.1',
            timeout =&gt; 3,
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>Asyncronous useragent for XML::RPC::Fast. Could be used in any AnyEvent application.</p> <h2>IMPLEMENTED METHODS</h2> <h3>new</h3> <h3>async = 1</h3> <h3>call</h3> <h2>SEE ALSO</h2>
<ul> <li>XML::RPC::UA <p>Base class (also contains documentation)</p> </li> <li>XML::RPC::UA::AnyEventSync <p>Syncronous UA using AnyEvent</p> </li> <li>AnyEvent <p>DBI of event-loop programming</p> </li> <li>AnyEvent::HTTP <p>HTTP-client using AnyEvent</p> </li>
</ul>
