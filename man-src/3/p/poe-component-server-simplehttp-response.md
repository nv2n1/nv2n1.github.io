---
title: "POE::Component::Server::SimpleHTTP::Response(3)"
name: "poe-component-server-simplehttp-response"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-simplehttp-response/"
description: "POE::Component::Server::SimpleHTTP::Response – Emulates a HTTP::Response object, used for SimpleHTTP"
---

<p>POE::Component::Server::SimpleHTTP::Response – Emulates a HTTP::Response object, used for SimpleHTTP</p> <h2>VERSION</h2>
<p>version 2.30</p> <h2>SYNOPSIS</h2>
<pre><code>        use POE::Component::Server::SimpleHTTP::Response;
        my $response = POE::Component::Server::SimpleHTTP::Response-&gt;new( $wheel_id, $connection );
        print $response-&gt;connection-&gt;remote_ip;</code></pre><h2>DESCRIPTION</h2>
<pre>        This module is used as a drop-in replacement, because we need to store the wheel ID + connection object for the response.
        Use $response-&gt;connection to get the SimpleHTTP::Connection object
</pre> <h3>EXPORT</h3>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<pre>        L&lt;POE::Component::Server::SimpleHTTP&gt;
        L&lt;POE::Component::Server::SimpleHTTP::Connection&gt;
</pre> <h2>AUTHOR</h2>
<p>Apocalypse &lt;APOCAL@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Apocalypse, Chris Williams, Eriam Schaffter, Marlon Bailey and Philip Gwyn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
