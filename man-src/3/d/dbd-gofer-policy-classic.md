---
title: "DBD::Gofer::Policy::classic(3)"
name: "dbd-gofer-policy-classic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-policy-classic/"
description: "DBD::Gofer::Policy::classic – The 'classic' policy for DBD::Gofer"
---

<p>DBD::Gofer::Policy::classic – The 'classic' policy for DBD::Gofer</p> <h2>SYNOPSIS</h2>
<pre><code>  $dbh = DBI-&gt;connect("dbi:Gofer:transport=...;policy=classic", ...)</code></pre><p>The "classic" policy is the default DBD::Gofer policy, so need not be included in the DSN.</p><h2>DESCRIPTION</h2>
<p>Temporary docs: See the source code for list of policies and their defaults.</p>
<p>In a future version the policies and their defaults will be defined in the pod and parsed out at load-time.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
