---
title: "OAuth::Lite2::Agent(3)"
name: "oauth-lite2-agent"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-agent/"
description: "OAuth::Lite2::Agent – Base class of preset-agents."
---

<p>OAuth::Lite2::Agent – Base class of preset-agents.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $agent = OAuth::Lite2::Client::Agent-&gt;new;
    my $res = $agent-&gt;request( $req );</code></pre><h2>DESCRIPTION</h2>
<p>Base class of preset-agents.</p> <h2>METHODS</h2> <h3>new (%args)</h3>
<p>Constructor you can set 'agent' that has same 'request' interface method as LWP::UserAgent. If you omit that, a simple LWP::UserAgent object is set by default.</p>

<pre>    my $agent = $class-&gt;new( agent =&gt; YourCustomAgent-&gt;new );
</pre> <h3>request ($req)</h3>
<p>Returns HTTP::Response object.</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Client::Agent::Dump, OAuth::Lite2::Client::Agent::Strict</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &quot;lyo.kato _at_ gmail.com&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
