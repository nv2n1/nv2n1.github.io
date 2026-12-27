---
title: "DBD::Gofer::Policy::pedantic(3)"
name: "dbd-gofer-policy-pedantic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-policy-pedantic/"
description: "DBD::Gofer::Policy::pedantic – The 'pedantic' policy for DBD::Gofer"
---

<p>DBD::Gofer::Policy::pedantic – The 'pedantic' policy for DBD::Gofer</p> <h2>SYNOPSIS</h2>
<pre><code>  $dbh = DBI-&gt;connect("dbi:Gofer:transport=...;policy=pedantic", ...)</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;pedantic&quot; policy tries to be as transparent as possible. To do this it makes round-trips to the server for almost every DBI method call.</p>
<p>This is the best policy to use when first testing existing code with Gofer. Once it's working well you should consider moving to the &quot;classic&quot; policy or defining your own policy class.</p>
<p>Temporary docs: See the source code for list of policies and their defaults.</p>
<p>In a future version the policies and their defaults will be defined in the pod and parsed out at load-time.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
