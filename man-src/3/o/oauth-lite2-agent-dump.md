---
title: "OAuth::Lite2::Agent::Dump(3)"
name: "oauth-lite2-agent-dump"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-agent-dump/"
description: "OAuth::Lite2::Agent::Dump – Preset User Agent class for debug"
---

<p>OAuth::Lite2::Agent::Dump – Preset User Agent class for debug</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = OAuth::Lite2::Client::WebApp-&gt;new(
        ..., # other params
        agent =&gt; OAuth::Lite2::Client::Agent::Dump-&gt;new,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is useful for debug.</p> <h2>METHODS</h2> <h3>request ($req)</h3>
<p>Append to the behavior of parent class, this method dumps the request and response object.</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Client::Agent, OAuth::Lite2::Client::Agent::Strict</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato _at_ gmail.com&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
