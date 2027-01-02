---
title: "XML::RPC::UA::AnyEventSync(3)"
name: "xml-rpc-ua-anyeventsync"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-ua-anyeventsync/"
description: "XML::RPC::UA::AnyEventSync – Syncronous XML::RPC useragent, using AnyEvent::HTTP"
---

<p>XML::RPC::UA::AnyEventSync – Syncronous XML::RPC useragent, using AnyEvent::HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::RPC::Fast;
    use XML::RPC::UA::AnyEventSync;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        $uri,
        ua =&gt; XML::RPC::UA::AnyEventSync-&gt;new(
            ua      =&gt; 'YourApp/0.1',
            timeout =&gt; 3,
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>Syncronous useragent for XML::RPC::Fast. Couldn't be used in any AnyEvent application since using condvar-&gt;recv in every call.</p> <h2>IMPLEMENTED METHODS</h2> <h3>new</h3> <h3>async = 0</h3> <h3>call</h3> <h2>SEE ALSO</h2>
<ul> <li>XML::RPC::UA <p>Base class (also contains documentation)</p> </li> <li>XML::RPC::UA::AnyEvent <p>Asyncronous UA using AnyEvent</p> </li> <li>AnyEvent <p>DBI of event-loop programming</p> </li> <li>AnyEvent::HTTP <p>HTTP-client using AnyEvent</p> </li>
</ul>
