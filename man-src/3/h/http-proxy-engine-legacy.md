---
title: "HTTP::Proxy::Engine::Legacy(3)"
name: "http-proxy-engine-legacy"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-engine-legacy/"
description: "HTTP::Proxy::Engine::Legacy – The \"older\" HTTP::Proxy engine"
---

<p>HTTP::Proxy::Engine::Legacy – The &quot;older&quot; HTTP::Proxy engine</p> <h2>SYNOPSIS</h2>
<pre><code>    my $proxy = HTTP::Proxy-&gt;new( engine =&gt; 'Legacy' );</code></pre><h2>DESCRIPTION</h2>
<p>This engine reproduces the older child creation algorithm of HTTP::Proxy.</p>
<p>Angelos Karageorgiou &quot;&lt;angelos@unix.gr&gt;&quot; reports:</p>
<p><i>I got the Legacy engine to work really fast under </i><i>&quot;Win32&quot;</i><i> with the following trick:</i></p>

<pre>    max_keep_alive_requests(1);
    max_clients(120);
    $HTTP::VERSION(1.0); # just in case
</pre>
<p><i>and it smokes.</i></p>
<p><i>It seems that forked children are really slow when calling select for handling </i><i>&quot;keep-alive&quot;</i><i>d requests!</i></p> <h2>METHODS</h2>
<p>The module defines the following methods, used by HTTP::Proxy main loop:</p>
<dl> 
<dt><b>start()</b></dt> 
<dd>Initialise the engine.</dd> 
<dt><b>run()</b></dt> 
<dd>Implements the forking logic: a new process is forked for each new incoming TCP connection.</dd> 
<dt><b>stop()</b></dt> 
<dd>Reap remaining child processes.</dd>
</dl>
<p>The following method is used by the engine internally:</p>
<dl> 
<dt><b>reap_zombies()</b></dt> 
<dd>Process the dead child processes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::Engine.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &quot;&lt;book@cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
