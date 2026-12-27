---
title: "DBD::Gofer::Transport::pipeone(3)"
name: "dbd-gofer-transport-pipeone"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-transport-pipeone/"
description: "DBD::Gofer::Transport::pipeone – DBD::Gofer client transport for testing"
---

<p>DBD::Gofer::Transport::pipeone – DBD::Gofer client transport for testing</p> <h2>SYNOPSIS</h2>
<pre><code>  $original_dsn = "...";
  DBI-&gt;connect("dbi:Gofer:transport=pipeone;dsn=$original_dsn",...)</code></pre><p>or, enable by setting the DBI_AUTOPROXY environment variable:</p><pre><code>  export DBI_AUTOPROXY="dbi:Gofer:transport=pipeone"</code></pre><h2>DESCRIPTION</h2>
<p>Connect via DBD::Gofer and execute each request by starting executing a subprocess.</p>
<p>This is, as you might imagine, spectacularly inefficient!</p>
<p>It's only intended for testing. Specifically it demonstrates that the server side is completely stateless.</p>
<p>It also provides a base class for the much more useful DBD::Gofer::Transport::stream transport.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>SEE ALSO</h2>
<p>DBD::Gofer::Transport::Base</p>
<p>DBD::Gofer</p>
