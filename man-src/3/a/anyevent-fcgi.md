---
title: "AnyEvent::FCGI(3)"
name: "anyevent-fcgi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-fcgi/"
description: "AnyEvent::FCGI – non-blocking FastCGI server"
---

<p>AnyEvent::FCGI – non-blocking FastCGI server</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent;
    use AnyEvent::FCGI;
    my $fcgi = new AnyEvent::FCGI(
        port =&gt; 9000,
        on_request =&gt; sub {
            my $request = shift;
            $request-&gt;respond(
                'OH HAI! QUERY_STRING is ' . $request-&gt;param('QUERY_STRING'),
                'Content-Type' =&gt; 'text/plain',
            );
        }
    );
    my $timer = AnyEvent-&gt;timer(
        after =&gt; 10,
        interval =&gt; 0,
        cb =&gt; sub {
            # shut down server after 10 seconds
            $fcgi = undef;
        }
    );
    AnyEvent-&gt;loop;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements non-blocking FastCGI server for event based applications.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This function creates a new FastCGI server and returns a new instance of a &quot;AnyEvent::FCGI&quot; object. To shut down the server just remove all references to this object.</p>
<p><i>PARAMETERS</i></p>
<dl> 
<dt>port =&gt; $port</dt> 
<dd>The TCP port the FastCGI server will listen on.</dd> 
<dt>host =&gt; $host</dt> 
<dd>The TCP address of the FastCGI server will listen on. If undefined 0.0.0.0 will be used.</dd> 
<dt>socket =&gt; $path</dt> 
<dd>Path to UNIX domain socket to listen. If specified, &quot;host&quot; and &quot;port&quot; parameters ignored.</dd> 
<dt>on_request =&gt; sub { }</dt> 
<dd>Reference to a handler to call when a new FastCGI request is received. It will be invoked as  <pre>    $on_request-&gt;($request)
    </pre> <p>where $request will be a new AnyEvent::FCGI::Request object.</p> </dd> 
<dt>backlog =&gt; $backlog</dt> 
<dd>Optional. Integer number of socket backlog (listen queue)</dd>
</dl> <h2>SEE ALSO</h2>
<p>AnyEvent, AnyEvent::FCGI::Request</p>
<p>This module based on FCGI::Async and FCGI::EV.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Vitaly Kramskikh, &lt;vkramskih@cpan.org&gt;</p>
