---
title: "OAuth::Lite2::Agent::PSGIMock(3)"
name: "oauth-lite2-agent-psgimock"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-agent-psgimock/"
description: "OAuth::Lite2::Agent::PSGIMock – Agent class for test which use PSGI App"
---

<p>OAuth::Lite2::Agent::PSGIMock – Agent class for test which use PSGI App</p> <h3>SYNOPSIS</h3>
<pre>    use Test::More;
    my $endpoint = OAuth::Lite2::Server::Endpoint::Token-&gt;new(
        data_handler =&gt; 'YourApp::DataHandler',
    );
    my $agent = OAuth::Lite2::Agent::PSGIMock-&gt;new( app =&gt; $endpoint );
    my $client = OAuth::Lite2::Client::UsernameAndPassword-&gt;new(
        client_id     =&gt; q{foo},
        client_secret =&gt; q{bar},
        agent         =&gt; $agent,
    );
    my $res = $client-&gt;get_access_token(
        username =&gt; q{buz},
        password =&gt; q{huga},
        scope    =&gt; q{email},
    );
    is($res-&gt;access_token, ...);
    is($res-&gt;refresh_token, ...);
</pre> <h2>DESCRIPTION</h2>
<p>This class is useful for test to check if your PSGI based server application acts as expected.</p> <h2>METHODS</h2> <h3>new (%args)</h3>
<p>parameters</p>
<dl> 
<dt>app (PSGI application)</dt> 

</dl> <h3>request ($req)</h3>
<p>handle request with PSIG application you set at constructor</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Client::Agent, OAuth::Lite2::Client::Agent::Strict OAuth::Lite2::Client::Agent::Dump</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato _at_ gmail.com&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
