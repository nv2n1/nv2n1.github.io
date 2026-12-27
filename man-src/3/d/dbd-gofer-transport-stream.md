---
title: "DBD::Gofer::Transport::stream(3)"
name: "dbd-gofer-transport-stream"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-transport-stream/"
description: "DBD::Gofer::Transport::stream – DBD::Gofer transport for stdio streaming"
---

<p>DBD::Gofer::Transport::stream – DBD::Gofer transport for stdio streaming</p> <h2>SYNOPSIS</h2>
<pre><code>  DBI-&gt;connect('dbi:Gofer:transport=stream;url=ssh:username@host.example.com;dsn=dbi:...',...)</code></pre><p>or, enable by setting the DBI_AUTOPROXY environment variable:</p><pre><code>  export DBI_AUTOPROXY='dbi:Gofer:transport=stream;url=ssh:username@host.example.com'</code></pre><h2>DESCRIPTION</h2>
<p>Without the &quot;url=&quot; parameter it launches a subprocess as</p>

<pre>  perl -MDBI::Gofer::Transport::stream -e run_stdio_hex
</pre>
<p>and feeds requests into it and reads responses from it. But that's not very useful.</p>
<p>With a &quot;url=ssh:username@host.example.com&quot; parameter it uses ssh to launch the subprocess on a remote system. That's much more useful!</p>
<p>It gives you secure remote access to DBI databases on any system you can login to. Using ssh also gives you optional compression and many other features (see the ssh manual for how to configure that and many other options via ~/.ssh/config file).</p>
<p>The actual command invoked is something like:</p>

<pre>  ssh -xq ssh:username@host.example.com bash -c $setup $run
</pre>
<p>where $run is the command shown above, and $command is</p>

<pre>  . .bash_profile 2&gt;/dev/null || . .bash_login 2&gt;/dev/null || . .profile 2&gt;/dev/null; exec &quot;$@&quot;
</pre>
<p>which is trying (in a limited and fairly unportable way) to setup the environment (PATH, PERL5LIB etc) as it would be if you had logged in to that system.</p>
<p>The &quot;&quot;perl&quot;&quot; used in the command will default to the value of $^X when not using ssh. On most systems that's the full path to the perl that's currently executing.</p> <h2>PERSISTENCE</h2>
<p>Currently gofer stream connections persist (remain connected) after all database handles have been disconnected. This makes later connections in the same process very fast.</p>
<p>Currently up to 5 different gofer stream connections (based on url) can persist. If more than 5 are in the cache when a new connection is made then the cache is cleared before adding the new connection. Simple but effective.</p> <h2>TO DO</h2>
<p>Document go_perl attribute</p>
<p>Automatically reconnect (within reason) if there's a transport error.</p>
<p>Decide on default for persistent connection - on or off? limits? ttl?</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>SEE ALSO</h2>
<p>DBD::Gofer::Transport::Base</p>
<p>DBD::Gofer</p>
