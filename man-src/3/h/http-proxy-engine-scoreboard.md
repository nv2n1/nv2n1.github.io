---
title: "HTTP::Proxy::Engine::ScoreBoard(3)"
name: "http-proxy-engine-scoreboard"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-engine-scoreboard/"
description: "HTTP::Proxy::Engine::ScoreBoard – A scoreboard-based HTTP::Proxy engine"
---

<p>HTTP::Proxy::Engine::ScoreBoard – A scoreboard-based HTTP::Proxy engine</p> <h2>SYNOPSIS</h2>
<pre><code>    my $proxy = HTTP::Proxy-&gt;new( engine =&gt; 'ScoreBoard' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a scoreboard-based engine to HTTP::Proxy.</p> <h2>METHODS</h2>
<p>The module defines the following methods, used by HTTP::Proxy main loop:</p>
<dl> 
<dt><b>start()</b></dt> 
<dd>Initialise the engine.</dd> 
<dt><b>run()</b></dt> 
<dd>Implements the forking logic: a new process is forked for each new incoming TCP connection.</dd> 
<dt><b>stop()</b></dt> 
<dd>Reap remaining child processes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::Engine.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &quot;&lt;book@cpan.org&gt;&quot;.</p>
<p>Many thanks to Randal L. Schwartz for his help in implementing this module.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
