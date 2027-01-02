---
title: "Role::REST::Client::Response(3)"
name: "role-rest-client-response"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-rest-client-response/"
description: "Role::REST::Client::Response – Response class for REST"
---

<p>Role::REST::Client::Response – Response class for REST</p> <h2>VERSION</h2>
<p>version 0.23</p> <h2>SYNOPSIS</h2>
<pre><code>    my $res = Role::REST::Client::Response-&gt;new(
        code          =&gt; '200',
        response      =&gt; HTTP::Response-&gt;new(...),
        error         =&gt; 0,
        data_callback =&gt; sub { sub { ... } },
    );</code></pre><h2>ATTRIBUTES</h2> <h3>code</h3>
<p>HTTP status code of the request</p> <h3>response</h3>
<p>HTTP::Response object. Use this if you need more information than status and content.</p> <h3>error</h3>
<p>The error description returned from the user agent when the HTTP status code is 500 or higher. More detail may be found by calling &quot;$res-&gt;response-&gt;content&quot;.</p> <h3>failed</h3>
<p>True if the request didn't succeed.</p> <h3>data</h3>
<p>The deserialized data. Returns an empty hashref if the response was unsuccessful.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-role-rest-client at rt.cpan.org, or through the web interface at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Role-REST-Client.</p> <h2>AUTHOR</h2>
<p>Kaare Rasmussen &lt;kaare at cpan dot org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Kaare Rasmussen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
