---
title: "AnyEvent::Connector(3)"
name: "anyevent-connector"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-connector/"
description: "AnyEvent::Connector – tcp_connect with transparent proxy handling"
---

<p>AnyEvent::Connector – tcp_connect with transparent proxy handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent::Connector;
    
    ## Specify the proxy setting explicitly.
    my $c = AnyEvent::Connector-&gt;new(
        proxy =&gt; 'http://proxy.example.com:8080',
        no_proxy =&gt; ['localhost', 'your-internal-domain.net']
    );
    
    ## Proxy setting from "http_proxy" and "no_proxy" environment variables.
    my $cenv = AnyEvent::Connector-&gt;new(
        env_proxy =&gt; "http",
    );
    
    ## Same API as AnyEvent::Socket::tcp_connect
    my $guard = $c-&gt;tcp_connect(
        "target.hogehoge.org", 80,
        sub {
            ## connect callback
            my ($fh ,$host, $port, $retry) = @_;
            ...;
        },
        sub {
            ## prepare calback
            my ($fh) = @_;
            ...;
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::Connector object has &quot;tcp_connect&quot; method compatible with that from AnyEvent::Socket, and it handles proxy settings transparently.</p> <h2>CLASS METHODS</h2> <h3>$conn = AnyEvent::Connector-&gt;new(%args)</h3>
<p>The constructor.</p>
<p>Fields in %args are:</p>
<dl> 
<dt>&quot;proxy&quot; =&gt; STR (optional)</dt> 
<dd>String of proxy URL. Currently only &quot;http&quot; proxy is supported. <p>If both &quot;proxy&quot; and &quot;env_proxy&quot; are not specified, the $conn will directly connect to the destination host.</p> <p>If both &quot;proxy&quot; and &quot;env_proxy&quot; are specified, setting by &quot;proxy&quot; is used.</p> <p>Setting empty string to &quot;proxy&quot; disables the proxy setting done by &quot;env_proxy&quot; option.</p> </dd> 
<dt>&quot;no_proxy&quot; =&gt; STR or ARRAYREF of STR (optional)</dt> 
<dd>String or array-ref of strings of domain names, to which the $conn will directly connect. <p>If both &quot;no_proxy&quot; and &quot;env_proxy&quot; are specified, setting by &quot;no_proxy&quot; is used.</p> <p>Setting empty string or empty array-ref to &quot;no_proxy&quot; disables the no_proxy setting done by &quot;env_proxy&quot; option.</p> </dd> 
<dt>&quot;env_proxy&quot; =&gt; STR (optional)</dt> 
<dd>String of protocol specifier. If specified, proxy settings for that protocol are loaded from environment variables, and $conn is created. <p>For example, if &quot;http&quot; is specified, &quot;http_proxy&quot; (or &quot;HTTP_PROXY&quot;) and &quot;no_proxy&quot; (or &quot;NO_PROXY&quot;) environment variables are used to set &quot;proxy&quot; and &quot;no_proxy&quot; options, respectively.</p> <p>&quot;proxy&quot; and &quot;no_proxy&quot; options have precedence over &quot;env_proxy&quot; option.</p> </dd>
</dl> <h2>OBJECT METHOD</h2> <h3>$guard = $conn-&gt;tcp_connect($host, $port, $connect_cb, $prepare_cb)</h3>
<p>Make a (possibly proxied) TCP connection to the given $host and $port.</p>
<p>If &quot;$conn-&gt;proxy_for($host, $port)&quot; returns &quot;undef&quot;, the behavior of this method is exactly the same as &quot;tcp_connect&quot; function from AnyEvent::Socket.</p>
<p>If &quot;$conn-&gt;proxy_for($host, $port)&quot; returns a proxy URL, it behaves in the following way.</p>
<ul> <li>It connects to the proxy, and tells the proxy to connect to the final destination, $host and $port.</li> <li>It runs $connect_cb after the connection to the proxy AND (hopefully) the connection between the proxy and the final destination are both established.  <pre>    $connect_cb-&gt;($cb_fh, $cb_host, $cb_port, $cb_retry)
    </pre> <p>$cb_fh is the filehandle to the proxy. $cb_host and $cb_port are the hostname and port of the proxy.</p> </li> <li>If the TCP connection to the proxy is established but the connection to the final destination fails for some reason, $connect_cb is called with no argument passed (just as the original &quot;tcp_connect&quot; does).</li> <li>If given, it runs $prepare_cb before it starts connecting to the proxy.</li>
</ul> <h3>$proxy = $conn-&gt;proxy_for($host, $port)</h3>
<p>If $conn uses a proxy to connect to the given $host and $port, it returns the string of the proxy URL. Otherwise, it returns &quot;undef&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::Socket</li> <li>AnyEvent::HTTP - it has &quot;tcp_connect&quot; option to implement proxy connection. You can use AnyEvent::Connector for it.</li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/debug-ito/AnyEvent-Connector&gt;</p> <h2>BUGS AND FEATURE REQUESTS</h2>
<p>Please report bugs and feature requests to my Github issues &lt;https://github.com/debug-ito/AnyEvent-Connector/issues&gt;.</p>
<p>Although I prefer Github, non-Github users can use CPAN RT &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=AnyEvent-Connector&gt;. Please send email to &quot;bug-AnyEvent-Connector at rt.cpan.org&quot; to report bugs if you do not have CPAN RT account.</p> <h2>AUTHOR</h2>
<p>Toshio Ito, &quot;&lt;toshioito at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Toshio Ito.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
