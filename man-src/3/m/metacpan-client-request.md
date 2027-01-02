---
title: "MetaCPAN::Client::Request(3)"
name: "metacpan-client-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-request/"
description: "MetaCPAN::Client::Request – Object used for making requests to MetaCPAN"
---

<p>MetaCPAN::Client::Request – Object used for making requests to MetaCPAN</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>ATTRIBUTES</h2> <h3>domain</h3>
<pre>    $mcpan = MetaCPAN::Client-&gt;new( domain =&gt; 'localhost' );
</pre>
<p>What domain to use for all requests.</p>
<p>Default: <b>https://fastapi.metacpan.org</b>.</p> <h3>base_url</h3>
<pre>    my $mcpan = MetaCPAN::Client-&gt;new(
        base_url =&gt; 'https://localhost:9999/v2',
    );
</pre>
<p>Instead of overriding the &quot;base_url&quot;, you should override the &quot;domain&quot;. The &quot;base_url&quot; will be set appropriately automatically.</p>
<p>Default: <i>https://$domain</i>.</p> <h3>debug</h3>
<p>debug-mode for more detailed error messages.</p> <h2>METHODS</h2> <h3>BUILDARGS</h3> <h3>fetch</h3>
<pre>    my $result = $mcpan-&gt;fetch('/release/Moose');
    # with parameters
    my $more = $mcpan-&gt;fetch(
        '/release/Moose',
        { param =&gt; 'value' },
    );
</pre>
<p>Fetches a path from MetaCPAN (post or get), and returns the decoded result.</p> <h3>ssearch</h3>
<p>Calls an Elasticsearch query and returns an MetaCPAN::Client::Scroll scroller object.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
