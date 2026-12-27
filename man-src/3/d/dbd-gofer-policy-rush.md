---
title: "DBD::Gofer::Policy::rush(3)"
name: "dbd-gofer-policy-rush"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-policy-rush/"
description: "DBD::Gofer::Policy::rush – The 'rush' policy for DBD::Gofer"
---

<p>DBD::Gofer::Policy::rush – The 'rush' policy for DBD::Gofer</p> <h2>SYNOPSIS</h2>
<pre><code>  $dbh = DBI-&gt;connect("dbi:Gofer:transport=...;policy=rush", ...)</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;rush&quot; policy tries to make as few round-trips as possible. It's the opposite end of the policy spectrum to the &quot;pedantic&quot; policy.</p>
<p>Temporary docs: See the source code for list of policies and their defaults.</p>
<p>In a future version the policies and their defaults will be defined in the pod and parsed out at load-time.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
