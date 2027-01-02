---
title: "OAuth::Lite2::Agent::Strict(3)"
name: "oauth-lite2-agent-strict"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-agent-strict/"
description: "OAuth::Lite2::Agent::Strict – Preset User Agent class for strict SSL"
---

<p>OAuth::Lite2::Agent::Strict – Preset User Agent class for strict SSL</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = OAuth::Lite2::Client::WebApp-&gt;new(
        ..., # other params
        agent =&gt; OAuth::Lite2::Client::Agent::Strict-&gt;new(
            https_version =&gt; $https_version,
            ..., # https parameters
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module is one of preset user-agent class. This is useful when you want check the SSL strictly.</p> <h2>METHODS</h2> <h3>request ($req)</h3>
<p>Append to the behavior of parent class, this method verify the SSL, and if it fails, it throws the exception.</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Client::Agent, OAuth::Lite2::Client::Agent::Dump</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato _at_ gmail.com&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
