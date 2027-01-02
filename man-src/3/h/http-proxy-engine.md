---
title: "HTTP::Proxy::Engine(3)"
name: "http-proxy-engine"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-engine/"
description: "HTTP::Proxy::Engine – Generic child process manager engine for HTTP::Proxy"
---

<p>HTTP::Proxy::Engine – Generic child process manager engine for HTTP::Proxy</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy;
    # use the default engine for your system
    my $proxy = HTTP::Proxy-&gt;new();
    # choose one
    my $proxy = HTTP::Proxy-&gt;new( engine =&gt; 'Old' );</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::Engine class is a front-end to actual proxy engine classes.</p>
<p>The role of an engine is to implement the main fork+serve loop with all the required bookkeeping. This is also a good way to test various implementation and/or try out new algorithms without too much difficulties.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new engine. The parameter &quot;engine&quot; is used to decide which kind of engine will be created. Other parameters are passed to the underlying engine. <p>This method also implement the subclasses constructor (they obviously do not need the &quot;engine&quot; parameter).</p> </dd>
</dl> <h2>CREATING YOUR OWN ENGINE</h2>
<p>It is possible to create one's own engine, by creating a simple subclass of HTTP::Proxy::Engine with the following methods:</p>
<dl> 
<dt><b>start()</b></dt> 
<dd>This method should handle any initialisation required when the engine starts.</dd> 
<dt><b>run()</b></dt> 
<dd>This method is the main loop of the master process. It defines how child processes are forked, checked and killed. <p>The engine MUST have a <b>run()</b> method, and it will be called again and again until the proxy exits.</p> <p>&quot;$self-&gt;proxy-&gt;daemon&quot; returns the listening socket that can accept() connections. The child must call &quot;$self-&gt;proxy-&gt;serve_connections()&quot; on the returned socket to handle actual TCP connections.</p> </dd> 
<dt><b>stop()</b></dt> 
<dd>This optional method should handle any cleanup procedures when the engine stops (typically when the main proxy process is killed).</dd>
</dl>
<p>A subclass may also define a %defaults hash (with &quot;our&quot;) that contains the default values for the fields used internaly.</p> <h2>METHODS PROVIDED TO SUBCLASSES</h2>
<p>HTTP::Proxy::Engine provides the following methods to its subclasses:</p>
<dl> 
<dt><b>proxy()</b></dt> 
<dd>Return the HTTP::Proxy object that runs the engine.</dd> 
<dt><b>max_clients()</b></dt> 
<dd>Get or set the maximum number of TCP clients, that is to say the maximum number of forked child process. <p>Some engines may understand a value of 0 as <i>do not fork at all</i>. This is what HTTP::Proxy::Engine::Legacy does.</p> </dd> 
<dt>make_accessors( @names )</dt> 
<dd>Create accessors named after @names in the subclass package. All accessors are read/write. This is a utility method. <p><b>This is a class method.</b></p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &quot;&lt;book@cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
