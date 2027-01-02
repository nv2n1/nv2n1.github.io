---
title: "POE::Component::Resolver(3)"
name: "poe-component-resolver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-resolver/"
description: "POE::Component::Resolver – A non-blocking getaddrinfo() resolver"
---

<p>POE::Component::Resolver – A non-blocking getaddrinfo() resolver</p> <h2>VERSION</h2>
<p>version 0.921</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl
        use warnings;
        use strict;
        use POE;
        use POE::Component::Resolver qw(AF_INET AF_INET6);
        my $r = POE::Component::Resolver-&gt;new(
                max_resolvers =&gt; 8,
                idle_timeout  =&gt; 5,
                af_order      =&gt; [ AF_INET6, AF_INET ],
                # sidecar_program =&gt; $path_to_program,
        );
        my @hosts = qw( ipv6-test.com );
        my $tcp   = getprotobyname("tcp");
        POE::Session-&gt;create(
                inline_states =&gt; {
                        _start =&gt; sub {
                                foreach my $host (@hosts) {
                                        $r-&gt;resolve(
                                                host    =&gt; $host,
                                                service =&gt; "http",
                                                event   =&gt; "got_response",
                                                hints   =&gt; { protocol =&gt; $tcp },
                                        ) or die $!;
                                }
                        },
                        _stop =&gt; sub { print "client session stopped\n" },
                        got_response =&gt; sub {
                                my ($error, $addresses, $request) = @_[ARG0..ARG2];
                                use YAML; print YAML::Dump(
                                        {
                                                error =&gt; $error,
                                                addr =&gt; $addresses,
                                                req =&gt; $request,
                                        }
                                );
                        },
                }
        );
        POE::Kernel-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Resolver performs <b>Socket::getaddrinfo()</b> calls in subprocesses where they're permitted to block as long as necessary.</p>
<p>By default it will run eight subprocesses and prefer address families in whatever order <b>getaddrinfo()</b> returns them. These defaults can be overridden with constructor parameters. <b>getaddrinfo()</b> delegates to the operating system's resolver, which may be reconfigured according to the usual conventions.</p> <h3>PUBLIC METHODS</h3>
<p><i>new</i></p>
<p>Create a new resolver. Returns an object that must be held and used to make requests. See the synopsis.</p>
<p>Accepts up to four optional named parameters.</p>
<p>&quot;af_order&quot; may contain an arrayref with the address families to permit, in the order in which they're preferred. Without &quot;af_order&quot;, the component will prefer IPv4 addresses over IPv6 for legacy compatibility. This may change in the future as IPv6 gains more widespread acceptance. See &quot;ENVIRONMENT VARIABLES&quot; for a way to override the default without hacking modules.</p>

<pre>        # Prefer IPv6 addresses, but also return IPv4 ones.
        my $r1 = POE::Component::Resolver-&gt;new(
                af_order =&gt; [ AF_INET6, AF_INET ]
        );
        # Only return IPv6 addresses,
        # or nothing in cases where only IPv4 addresses exist.
        my $r2 = POE::Component::Resolver-&gt;new(
                af_order =&gt; [ AF_INET6 ]
        );
</pre>
<p>&quot;idle_timeout&quot; determines how long to keep idle resolver subprocesses before cleaning them up, in seconds. It defaults to 15.0 seconds.</p>
<p>&quot;max_resolvers&quot; controls the component's parallelism by defining the maximum number of sidecar processes to manage. It defaults to 8, but fewer or more processes can be configured depending on the resources you have available and the amount of parallelism you require.</p>

<pre>        # One at a time, but without the pesky blocking.
        my $r3 = POE::Component::Resolver-&gt;new( max_resolvers =&gt; 1 );
</pre>
<p>&quot;sidecar_program&quot; contains the disk location of a program that will perform blocking lookups on standard input and print the results on standard output. The sidecar program is needed only in special environments where the bundling and execution of extra utilities is tricky. PAR is one such environment.</p>
<p>The sidecar program needs to contain at least two statements:</p>

<pre>        use POE::Component::Resolver::Sidecar;
        POE::Component::Resover::Sidecar-&gt;main();
</pre>
<p><i>resolve</i></p>
<p><b>resolve()</b> begins a new request to resolve a domain. The request will be enqueued in the component until a sidecar process can service it. <b>resolve()</b> returns a request ID that may be used to <b>cancel()</b> a request before it has completed (or undef if the request couldn't begin, such as during shutdown). Resolve requires two parameters and accepts some additional optional ones.</p>
<p>&quot;host&quot; and &quot;service&quot; are required and contain the host (name or Internet address) and service (name or numeric port) that will be passed verbatim to <b>getaddrinfo()</b>. See Socket for details.</p>
<p>&quot;event&quot; is optional; it contains the name of the event that will contain the resolver response. If omitted, it will default to &quot;resolver_response&quot;; you may want to specify a shorter event name.</p>
<p>&quot;hints&quot; is optional. If specified, it must contain a hashref of hints exactly as <b>getaddrinfo()</b> expects them. See Socket for details.</p>
<p>&quot;misc&quot; is optional continuation data that will be passed back in the response. It may contain any type of data the application requires.</p>
<p><i>cancel</i></p>
<p>Cancel a request, given the request's ID.</p>

<pre>        my $request_id = $resolver-&gt;resolve(&quot;poe.dyndns.org&quot;, &quot;http&quot;);
        $resolver-&gt;cancel($request_id);
</pre>
<p><i>shutdown</i></p>
<p>Shut down the resolver. POE::Component::Resolver retains resources including child processes for up to &quot;idle_timeout&quot; seconds. This may keep programs running up to &quot;idle_timeout&quot; seconds longer than they should.</p>
<p>POE::Component::Resolver will release its resources (including child processes) when its <b>shutdown()</b> method is called.</p>
<p><i>unpack_addr</i></p>
<p>In scalar context, unpack_addr($response_addr_hashref) returns the addr element of $response_addr_hashref in a numeric form appropriate for the address family of the address.</p>

<pre>        sub handle_resolver_response {
                my ($error, $addresses, $request) = @_[ARG0..ARG2];
                foreach my $a (@$addresses) {
                        my $numeric_addr = $resolver-&gt;unpack_addr($a);
                        print &quot;$request-&gt;{host} = $numeric_addr\n&quot;;
                }
        }
</pre>
<p>In list context, it returns the numeric port and address.</p>

<pre>        sub handle_resolver_response {
                my ($error, $addresses, $request) = @_[ARG0..ARG2];
                foreach my $a (@$addresses) {
                        my ($$numeric_addr, $port) = $resolver-&gt;unpack_addr($a);
                        print &quot;$request-&gt;{host} = $numeric_addr\n&quot;;
                }
        }
</pre>
<p><b>unpack_addr()</b> is a convenience wrapper around <b>getnameinfo()</b> from Socket. You're certainly welcome to use the discrete function instead.</p>
<p><b>unpack_addr()</b> returns bleak emptiness on failure, regardless of context. You can check for undef return.</p> <h3>PUBLIC EVENTS</h3>
<p><i>resolver_response</i></p>
<p>The resolver response event includes three parameters.</p>
<p>$_[ARG0] and $_[ARG1] contain the retrn values from Socket's <b>getaddrinfo()</b> call. These are an error message (if the call failed), and an arrayref of address structures if the call succeeded.</p>
<p>The component provides its own error message, 'component shut down'. This response is given for every pending request at the time the user shuts down the component.</p>
<p>$_[ARG2] contains a hashref of information provided to the <b>resolve()</b> method. Specifically, the values of <b>resolve()</b>'s &quot;host&quot;, &quot;service&quot; and &quot;misc&quot; parameters.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>POCO_RESOLVER_IPV</h3>
<p>The POCO_RESOLVER_IPV environment variable sets this component's default Internet Protocol Version search order. If the variable exists, it should contain a string with the numbers 4 and/or 6. POE::Component::Resolver will treate these as Internet Protocol versions to consider, in the order they are preferred.</p>
<p>POE::Component::Resolver's <b>new()</b> method accepts an &quot;af_order&quot; parameter that overrides this environment variable.</p>
<p>Default to IPv4 addresses only:</p>

<pre>        export POCO_RESOLVER_IPV=4
</pre>
<p>Default to IPv6 addresses only:</p>

<pre>        export POCO_RESOLVER_IPV=6
</pre>
<p>Prefer IPv6, but accept IPv4 if needed:</p>

<pre>        export POCO_RESOLVER_IPV=64
</pre>
<p>Prefer IPv4, but accept IPv6 if needed:</p>

<pre>        export POCO_RESOLVER_IPV=46
</pre> <h2>COMPATIBILITY ISSUES</h2> <h3>Microsoft Windows</h3>
<p>This module requires &quot;Microsoft TCP/IP version 6&quot; to be installed. Steps for Windows XP Pro (the steps for your particular version of Windows may be subtly or drastically different):</p>
<ul> <li>Open your Control Panel</li> <li>Open your Network Connections</li> <li>Select your network connection from the available one(s)</li> <li>In the Local Area Connection Status dialog, click the Properties button</li> <li>If &quot;Microsoft TCP/IP version 6&quot; is listed as an item being used, you are done.</li> <li>Otherwise click Install...</li> <li>Choose to add a Protocol</li> <li>And install &quot;Microsoft TCP/IP version 6&quot; from the list of network protocols.</li>
</ul> <h2>BUGS</h2>
<p>There is no timeout on requests.</p>
<p>There is no way to cancel a pending request.</p> <h2>TROUBLESHOOTING</h2> <h3>programs linger for several seconds before exiting</h3>
<p>Programs should <b>shutdown()</b> their POE::Component::Resolver objects when they are through needing asynchronous DNS resolution. Programs should additionally destroy their resolvers if they intend to run awhile and want to reuse the memory they consume.</p>
<p>In some cases, it may be necessary to shutdown components that perform asynchronous DNS using POE::Component::Resolver... such as POE::Component::IRC, POE::Component::Client::Keepalive and POE::Component::Client::HTTP.</p>
<p>By default, the resolver subprocesses hang around for idle_timeout, which defaults to 15.0 seconds. Destroying the Resolver object will clean up the process pool. Assuming only that is keeping the event loop active, the program will then exit cleanly.</p>
<p>Alternatively, reduce idle_timeout to a more manageable number, such as 5.0 seconds.</p>
<p>Otherwise something else may also be keeping the event loop active.</p> <h2>LICENSE</h2>
<p>Except where otherwise noted, this distribution is Copyright 2011 by Rocco Caputo. All rights reserved. This distribution is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
