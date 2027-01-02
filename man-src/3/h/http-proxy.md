---
title: "HTTP::Proxy(3)"
name: "http-proxy"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy/"
description: "HTTP::Proxy – A pure Perl HTTP proxy"
---

<p>HTTP::Proxy – A pure Perl HTTP proxy</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy;
    # initialisation
    my $proxy = HTTP::Proxy-&gt;new( port =&gt; 3128 );
    # alternate initialisation
    my $proxy = HTTP::Proxy-&gt;new;
    $proxy-&gt;port( 3128 ); # the classical accessors are here!
    # this is a MainLoop-like method
    $proxy-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an HTTP proxy, using an HTTP::Daemon to accept client connections, and an LWP::UserAgent to ask for the requested pages.</p>
<p>The most interesting feature of this proxy object is its ability to filter the HTTP requests and responses through user-defined filters.</p>
<p>Once the proxy is created, with the new() method, it is possible to alter its behaviour by adding so-called &quot;filters.&quot; This is done by the push_filter() method. Once the filter is ready to run, it can be launched, with the start() method. This method does not normally return until the proxy is killed or otherwise stopped.</p>
<p>An important thing to note is that the proxy is (except when running the &quot;NoFork&quot; engine) a <i>forking</i> proxy: it doesn't support passing information between child processes, and you can count on reliable information passing only during a single HTTP connection (request + response).</p> <h2>FILTERS</h2>
<p>You can alter the way the default HTTP::Proxy works by plugging callbacks (filter objects, actually) at different stages of the request/response handling.</p>
<p>When a request is received by the HTTP::Proxy object, it is filtered through a standard filter that transforms the request according to RFC 2616 (by adding the &quot;Via:&quot; header, and other transformations). This is the default, bare minimum behaviour.</p>
<p>The response is also filtered in the same manner. There is a total of four filter chains: &quot;request-headers&quot;, &quot;request-body&quot;, &quot;response-headers&quot; and &quot;response-body&quot;.</p>
<p>You can add your own filters to the default ones with the push_filter() method. The method pushes a filter on the appropriate filter stack.</p>

<pre>    $proxy-&gt;push_filter( response =&gt; $filter );
</pre>
<p>The headers/body category is determined by the base class of the filter. There are two base classes for filters, which are HTTP::Proxy::HeaderFilter and HTTP::Proxy::BodyFilter (the names are self-explanatory). See the documentation of those two classes to find out how to write your own header and body filters.</p>
<p>The named parameter is used to determine the request/response part.</p>
<p>It is possible to push the same filter on the request and response stacks, as in the following example:</p>

<pre>    $proxy-&gt;push_filter( request =&gt; $filter, response =&gt; $filter );
</pre>
<p>If several filters match the message, they will be applied in the order they were pushed on their filter stack.</p>
<p>Named parameters can be used to create the match routine. They are:</p>

<pre>    method - the request method
    scheme - the URI scheme
    host   - the URI authority (host:port)
    path   - the URI path
    query  - the URI query string
    mime   - the MIME type (for a response-body filter)
</pre>
<p>The filters are applied only when all the the parameters match the request or the response. All these named parameters have default values, which are:</p>

<pre>    method =&gt; 'OPTIONS,GET,HEAD,POST,PUT,DELETE,TRACE,CONNECT'
    scheme =&gt; 'http'
    host   =&gt; ''
    path   =&gt; ''
    query  =&gt; ''
    mime   =&gt; 'text/*'
</pre>
<p>The &quot;mime&quot; parameter is a glob-like string, with a required &quot;/&quot; character and a &quot;*&quot; as a wildcard. Thus, &quot;*/*&quot; matches <i>all</i> responses, and &quot;&quot; those with no &quot;Content-Type:&quot; header. To match any repines (with or without a &quot;Content-Type:&quot; header), use &quot;undef&quot;.</p>
<p>The &quot;mime&quot; parameter is only meaningful with the &quot;response-body&quot; filter stack. It is ignored if passed to any other filter stack.</p>
<p>The &quot;method&quot; and &quot;scheme&quot; parameters are strings consisting of comma-separated values. The &quot;host&quot; and &quot;path&quot; parameters are regular expressions.</p>
<p>A match routine is compiled by the proxy and used to check if a particular request or response must be filtered through a particular filter.</p>
<p>It is also possible to push several filters on the same stack with the same match subroutine:</p>

<pre>    # convert italics to bold
    $proxy-&gt;push_filter(
        mime     =&gt; 'text/html',
        response =&gt; HTTP::Proxy::BodyFilter::tags-&gt;new(),
        response =&gt; HTTP::Proxy::BodyFilter::simple-&gt;new(
            sub { ${ $_[1] } =~ s!(&lt;/?)i&gt;!$1b&gt;!ig }
        )
    );
</pre>
<p>For more details regarding the creation of new filters, check the HTTP::Proxy::HeaderFilter and HTTP::Proxy::BodyFilter documentation.</p>
<p>Here's an example of subclassing a base filter class:</p>

<pre>    # fixes a common typo ;-)
    # but chances are that this will modify a correct URL
    {
        package FilterPerl;
        use base qw( HTTP::Proxy::BodyFilter );
        sub filter {
            my ( $self, $dataref, $message, $protocol, $buffer ) = @_;
            $$dataref =~ s/PERL/Perl/g;
        }
    }
    $proxy-&gt;push_filter( response =&gt; FilterPerl-&gt;new() );
</pre>
<p>Other examples can be found in the documentation for HTTP::Proxy::HeaderFilter, HTTP::Proxy::BodyFilter, HTTP::Proxy::HeaderFilter::simple, HTTP::Proxy::BodyFilter::simple.</p>

<pre>    # a simple anonymiser
    # see eg/anonymiser.pl for the complete code
    $proxy-&gt;push_filter(
        mime    =&gt; undef,
        request =&gt; HTTP::Proxy::HeaderFilter::simple-&gt;new(
            sub { $_[1]-&gt;remove_header(qw( User-Agent From Referer Cookie )) },
        ),
        response =&gt; HTTP::Proxy::HeaderFilter::simple-&gt;new(
            sub { $_[1]-&gt;remove_header(qw( Set-Cookie )); },
        )
    );
</pre>
<p>IMPORTANT: If you use your own LWP::UserAgent, you must install it before your calls to push_filter(), otherwise the match method will make wrong assumptions about the schemes your agent supports.</p>
<p>NOTE: It is likely that possibility of changing the agent or the daemon may disappear in future versions.</p> <h2>METHODS</h2> <h3>Constructor and initialisation</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>The new() method creates a new HTTP::Proxy object. All attributes can be passed as parameters to replace the default. <p>Parameters that are not HTTP::Proxy attributes will be ignored and passed to the chosen HTTP::Proxy::Engine object.</p> </dd> 
<dt><b>init()</b></dt> 
<dd>init() initialise the proxy without starting it. It is usually not needed. <p>This method is called by start() if needed.</p> </dd> 
<dt><b>push_filter()</b></dt> 
<dd>The push_filter() method is used to add filters to the proxy. It is fully described in section FILTERS.</dd>
</dl> <h3>Accessors and mutators</h3>
<p>HTTP::Proxy class has several accessors and mutators.</p>
<p>Called with arguments, the accessor returns the current value. Called with a single argument, it sets the current value and returns the previous one, in case you want to keep it.</p>
<p>If you call a read-only accessor with a parameter, this parameter will be ignored.</p>
<p>The defined accessors are (in alphabetical order):</p>
<dl> 
<dt>agent</dt> 
<dd>The LWP::UserAgent object used internally to connect to remote sites.</dd> 
<dt>chunk</dt> 
<dd>The chunk size for the LWP::UserAgent callbacks.</dd> 
<dt>client_socket (read-only)</dt> 
<dd>The socket currently connected to the client. Mostly useful in filters.</dd> 
<dt>client_headers</dt> 
<dd>This attribute holds a reference to the client headers set up by LWP::UserAgent (&quot;Client-Aborted&quot;, &quot;Client-Bad-Header-Line&quot;, &quot;Client-Date&quot;, &quot;Client-Junk&quot;, &quot;Client-Peer&quot;, &quot;Client-Request-Num&quot;, &quot;Client-Response-Num&quot;, &quot;Client-SSL-Cert-Issuer&quot;, &quot;Client-SSL-Cert-Subject&quot;, &quot;Client-SSL-Cipher&quot;, &quot;Client-SSL-Warning&quot;, &quot;Client-Transfer-Encoding&quot;, &quot;Client-Warning&quot;). <p>They are removed by the filter HTTP::Proxy::HeaderFilter::standard from the request and response objects received by the proxy.</p> <p>If a filter (such as a SSL certificate verification filter) need to access them, it must do it through this accessor.</p> </dd> 
<dt>conn (read-only)</dt> 
<dd>The number of connections processed by this HTTP::Proxy instance.</dd> 
<dt>daemon</dt> 
<dd>The HTTP::Daemon object used to accept incoming connections. (You usually never need this.)</dd> 
<dt>engine</dt> 
<dd>The HTTP::Proxy::Engine object that manages the child processes.</dd> 
<dt>hop_headers</dt> 
<dd>This attribute holds a reference to the hop-by-hop headers (&quot;Connection&quot;, &quot;Keep-Alive&quot;, &quot;Proxy-Authenticate&quot;, &quot;Proxy-Authorization&quot;, &quot;TE&quot;, &quot;Trailers&quot;, &quot;Transfer-Encoding&quot;, &quot;Upgrade&quot;). <p>They are removed by the filter HTTP::Proxy::HeaderFilter::standard from the request and response objects received by the proxy.</p> <p>If a filter (such as a proxy authorisation filter) need to access them, it must do it through this accessor.</p> </dd> 
<dt>host</dt> 
<dd>The proxy HTTP::Daemon host (default: 'localhost'). <p>This means that by default, the proxy answers only to clients on the local machine. You can pass a specific interface address or &quot;&quot;/&quot;undef&quot; for any interface.</p> <p>This default prevents your proxy to be used as an anonymous proxy by script kiddies.</p> </dd> 
<dt>known_methods( @groups ) (read-only)</dt> 
<dd>This method returns all HTTP (and extensions to HTTP) known to &quot;HTTP::Proxy&quot;. Methods are grouped by type. Known method groups are: &quot;HTTP&quot;, &quot;WebDAV&quot; and &quot;DeltaV&quot;. <p>Called with an empty list, this method will return all known methods. This method is case-insensitive, and will carp() if an unknown group name is passed.</p> </dd> 
<dt>logfh</dt> 
<dd>A filehandle to a logfile (default: *STDERR).</dd> 
<dt>logmask( [$mask] )</dt> 
<dd>Be verbose in the logs (default: &quot;NONE&quot;). <p>Here are the various elements that can be added to the mask (their values are powers of 2, starting from 0 and listed here in ascending order):</p>  <pre>    NONE    - Log only errors
    PROXY   - Proxy information
    STATUS  - Requested URL, response status and total number
              of connections processed
    PROCESS - Subprocesses information (fork, wait, etc.)
    SOCKET  - Information about low-level sockets
    HEADERS - Full request and response headers are sent along
    FILTERS - Filter information
    DATA    - Data received by the filters
    CONNECT - Data transmitted by the CONNECT method
    ENGINE  - Engine information
    ALL     - Log all of the above
    </pre> <p>If you only want status and process information, you can use:</p>  <pre>    $proxy-&gt;logmask( STATUS | PROCESS );
    </pre> <p>Note that all the logging constants are not exported by default, but by the &quot;:log&quot; tag. They can also be exported one by one.</p> </dd> 
<dt>loop (read-only)</dt> 
<dd>Internal. False when the main loop is about to be broken.</dd> 
<dt>max_clients</dt> 
 
<dt>maxchild</dt> 
<dd>The maximum number of child process the HTTP::Proxy object will spawn to handle client requests (default: depends on the engine). <p>This method is currently delegated to the HTTP::Proxy::Engine object.</p> <p>&quot;maxchild&quot; is deprecated and will disappear.</p> </dd> 
<dt>max_connections</dt> 
 
<dt>maxconn</dt> 
<dd>The maximum number of TCP connections the proxy will accept before returning from <b>start()</b>. 0 (the default) means never stop accepting connections. <p>&quot;maxconn&quot; is deprecated.</p> <p>Note: &quot;max_connections&quot; will be deprecated soon, for two reasons: 1) it is more of an HTTP::Proxy::Engine attribute, 2) not all engines will support it.</p> </dd> 
<dt>max_keep_alive_requests</dt> 
 
<dt>maxserve</dt> 
<dd>The maximum number of requests the proxy will serve in a single connection. (same as &quot;MaxRequestsPerChild&quot; in Apache) <p>&quot;maxserve&quot; is deprecated.</p> </dd> 
<dt>port</dt> 
<dd>The proxy HTTP::Daemon port (default: 8080).</dd> 
<dt>request</dt> 
<dd>The request originally received by the proxy from the user-agent, which will be modified by the request filters.</dd> 
<dt>response</dt> 
<dd>The response received from the origin server by the proxy. It is normally &quot;undef&quot; until the proxy actually receives the beginning of a response from the origin server. <p>If one of the request filters sets this attribute, it &quot;short-circuits&quot; the request/response scheme, and the proxy will return this response (which is NOT filtered through the response filter stacks) instead of the expected origin server response. This is useful for caching (though Squid does it much better) and proxy authentication, for example.</p> </dd> 
<dt>stash</dt> 
<dd>The stash is a hash where filters can store data to share between them. <p>The <b>stash()</b> method can be used to set the whole hash (with a HASH reference). To access individual keys simply do:</p>  <pre>    $proxy-&gt;stash( 'bloop' );
    </pre> <p>To set it, type:</p>  <pre>    $proxy-&gt;stash( bloop =&gt; 'owww' );
    </pre> <p>It's also possibly to get a reference to the stash:</p>  <pre>    my $s = $filter-&gt;proxy-&gt;stash();
    $s-&gt;{bang} = 'bam';
    # $proxy-&gt;stash( 'bang' ) will now return 'bam'
    </pre> <p><b>Warning:</b> since the proxy forks for each TCP connection, the data is only shared between filters in the same child process.</p> </dd> 
<dt>timeout</dt> 
<dd>The timeout used by the internal LWP::UserAgent (default: 60).</dd> 
<dt>url (read-only)</dt> 
<dd>The url where the proxy can be reached.</dd> 
<dt>via</dt> 
<dd>The content of the Via: header. Setting it to an empty string will prevent its addition. (default: &quot;$hostname (HTTP::Proxy/$VERSION)&quot;)</dd> 
<dt>x_forwarded_for</dt> 
<dd>If set to a true value, the proxy will send the &quot;X-Forwarded-For:&quot; header. (default: true)</dd>
</dl> <h3>Connection handling methods</h3>
<dl> 
<dt><b>start()</b></dt> 
<dd>This method works like Tk's &quot;MainLoop&quot;: you hand over control to the HTTP::Proxy object you created and configured. <p>If &quot;maxconn&quot; is not zero, start() will return after accepting at most that many connections. It will return the total number of connexions.</p> </dd> 
<dt><b>serve_connections()</b></dt> 
<dd>This is the internal method used to handle each new TCP connection to the proxy.</dd>
</dl> <h3>Other methods</h3>
<dl> 
<dt>log( $level, $prefix, $message )</dt> 
<dd>Adds $message at the end of &quot;logfh&quot;, if $level matches &quot;logmask&quot;. The log() method also prints a timestamp. <p>The output looks like:</p>  <pre>    [Thu Dec  5 12:30:12 2002] ($$) $prefix: $message
    </pre> <p>where $$ is the current process's id.</p> <p>If $message is a multiline string, several log lines will be output, each line starting with $prefix.</p> </dd> 
<dt>is_protocol_supported( $scheme )</dt> 
<dd>Returns a boolean indicating if $scheme is supported by the proxy. <p>This method is only used internally.</p> <p>It is essential to allow HTTP::Proxy users to create &quot;pseudo-schemes&quot; that LWP doesn't know about, but that one of the proxy filters can handle directly. New schemes are added as follows:</p>  <pre>    $proxy-&gt;init();    # required to get an agent
    $proxy-&gt;agent-&gt;protocols_allowed(
        [ @{ $proxy-&gt;agent-&gt;protocols_allowed }, 'myhttp' ] );
    </pre> </dd> 
<dt><b>new_connection()</b></dt> 
<dd>Increase the proxy's TCP connections counter. Only used by HTTP::Proxy::Engine objects.</dd>
</dl> <h3>Apache-like attributes</h3>
<p>HTTP::Proxy has several Apache-like attributes that control the way the HTTP and TCP connections are handled.</p>
<p>The following attributes control the TCP connection. They are passed to the underlying HTTP::Proxy::Engine, which may (or may not) use them to change its behaviour.</p>
<dl> 
<dt>start_servers</dt> 
<dd>Number of child process to fork at the beginning.</dd> 
<dt>max_clients</dt> 
<dd>Maximum number of concurrent TCP connections (i.e. child processes).</dd> 
<dt>max_requests_per_child</dt> 
<dd>Maximum number of TCP connections handled by the same child process.</dd> 
<dt>min_spare_servers</dt> 
<dd>Minimum number of inactive child processes.</dd> 
<dt>max_spare_servers</dt> 
<dd>Maximum number of inactive child processes.</dd>
</dl>
<p>Those attributes control the HTTP connection:</p>
<dl> 
<dt>keep_alive</dt> 
<dd>Support for keep alive HTTP connections.</dd> 
<dt>max_keep_alive_requests</dt> 
<dd>Maximum number of HTTP connections within a single TCP connection.</dd> 
<dt>keep_alive_timeout</dt> 
<dd>Timeout for keep-alive connection.</dd>
</dl> <h2>EXPORTED SYMBOLS</h2>
<p>No symbols are exported by default. The &quot;:log&quot; tag exports all the logging constants.</p> <h2>BUGS</h2>
<p>This module does not work under Windows, but I can't see why, and do not have a development platform under that system. Patches and explanations very welcome.</p>
<p>I guess it is because fork() is not well supported.</p>

<pre>    $proxy-&gt;maxchild(0);
</pre>
<dl> 
<dt>However, David Fishburn says:</dt> 
<dd>This did not work for me under WinXP - ActiveState Perl 5.6, but it DOES work on WinXP ActiveState Perl 5.8.</dd>
</dl>
<p>Several people have tried to help, but we haven't found a way to make it work correctly yet.</p>
<p>As from version 0.16, the default engine is HTTP::Proxy::Engine::NoFork. Let me know if it works better.</p> <h2>SEE ALSO</h2>
<p>HTTP::Proxy::Engine, HTTP::Proxy::BodyFilter, HTTP::Proxy::HeaderFilter, the examples in <i>eg/</i>.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p>
<p>There is also a mailing-list: http-proxy@mongueurs.net for general discussion about HTTP::Proxy.</p> <h2>THANKS</h2>
<p>Many people helped me during the development of this module, either on mailing-lists, IRC or over a beer in a pub...</p>
<p>So, in no particular order, thanks to the libwww-perl team for such a terrific suite of modules, perl-qa (tips for testing), the French Perl <i>Mongueurs</i> (for code tricks, beers and encouragements) and my growing user base... &quot;;-)&quot;</p>
<p>I'd like to particularly thank Dan Grigsby, who's been using HTTP::Proxy since 2003 (before the filter classes even existed). He is apparently making a living from a product based on HTTP::Proxy. Thanks a lot for your confidence in my work!</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
