---
title: "XML::RPC::UA::Curl(3)"
name: "xml-rpc-ua-curl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-ua-curl/"
description: "XML::RPC::UA::Curl – XML::RPC useragent, using Curl"
---

<p>XML::RPC::UA::Curl – XML::RPC useragent, using Curl</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::RPC::Fast;
    use XML::RPC::UA::Curl;
    
    my $rpc = XML::RPC::Fast-&gt;new(
        $uri,
        ua =&gt; XML::RPC::UA::Curl-&gt;new(
            ua      =&gt; 'YourApp/0.1',
            timeout =&gt; 3,
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>Default syncronous useragent for XML::RPC::Fast</p> <h2>IMPLEMENTED METHODS</h2> <h3>new</h3> <h3>async = 0</h3> <h3>call</h3> <h2>SEE ALSO</h2>
<ul> <li>XML::RPC::UA <p>Base class (also contains documentation)</p> </li> <li>XML::RPC::UA::AnyEvent</li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008-2011 Mons Anderson, Andrii Kostenko.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons@cpan.org&gt;&quot;, Andrii Kostenko &quot;&lt;andrey@kostenko.name&gt;&quot;</p>
