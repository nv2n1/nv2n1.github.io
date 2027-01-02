---
title: "MetaCPAN::Client::Role::HasUA(3)"
name: "metacpan-client-role-hasua"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-role-hasua/"
description: "MetaCPAN::Client::Role::HasUA – Role for supporting user-agent attribute"
---

<p>MetaCPAN::Client::Role::HasUA – Role for supporting user-agent attribute</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>ATTRIBUTES</h2> <h3>ua</h3>
<pre>    my $mcpan = MetaCPAN::Client-&gt;new( ua =&gt; HTTP::Tiny-&gt;new(...) );
</pre>
<p>The user agent object for running requests.</p>
<p>It must provide an interface that matches HTTP::Tiny. Explicitly:</p>
<ul> <li>Implement <b>post()</b> <p>Method &quot;post&quot; must be available that accepts a request URL and a hashref of options.</p> </li> <li>Implement <b>get()</b> <p>Method &quot;get&quot; must be available that accepts a request URL.</p> </li> <li>Return result hashref <p>Must return a result hashref which has key &quot;success&quot; and key &quot;content&quot;.</p> </li>
</ul>
<p>Default: HTTP::Tiny,</p> <h3>ua_args</h3>
<pre>    my $mcpan = MetaCPAN::Client-&gt;new(
        ua_args =&gt; [ agent =&gt; 'MyAgent' ],
    );
</pre>
<p>Arguments sent to the user agent.</p>
<p>Default: user agent string: <b>MetaCPAN::Client/$version</b>.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
