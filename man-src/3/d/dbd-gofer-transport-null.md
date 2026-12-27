---
title: "DBD::Gofer::Transport::null(3)"
name: "dbd-gofer-transport-null"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-transport-null/"
description: "DBD::Gofer::Transport::null – DBD::Gofer client transport for testing"
---

<p>DBD::Gofer::Transport::null – DBD::Gofer client transport for testing</p> <h2>SYNOPSIS</h2>
<pre><code>  my $original_dsn = "..."
  DBI-&gt;connect("dbi:Gofer:transport=null;dsn=$original_dsn",...)</code></pre><p>or, enable by setting the DBI_AUTOPROXY environment variable:</p><pre><code>  export DBI_AUTOPROXY="dbi:Gofer:transport=null"</code></pre><h2>DESCRIPTION</h2>
<p>Connect via DBD::Gofer but execute the requests within the same process.</p>
<p>This is a quick and simple way to test applications for compatibility with the (few) restrictions that DBD::Gofer imposes.</p>
<p>It also provides a simple, portable way for the DBI test suite to be used to test DBD::Gofer on all platforms with no setup.</p>
<p>Also, by measuring the difference in performance between normal connections and connections via &quot;dbi:Gofer:transport=null&quot; the basic cost of using DBD::Gofer can be measured. Furthermore, the additional cost of more advanced transports can be isolated by comparing their performance with the null transport.</p>
<p>The &quot;t/85gofer.t&quot; script in the DBI distribution includes a comparative benchmark.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>SEE ALSO</h2>
<p>DBD::Gofer::Transport::Base</p>
<p>DBD::Gofer</p>
