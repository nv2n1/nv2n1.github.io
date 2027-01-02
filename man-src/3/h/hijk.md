---
title: "Hijk(3)"
name: "hijk"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hijk/"
description: "Hijk – Fast & minimal low-level HTTP client"
---

<p>Hijk – Fast &amp; minimal low-level HTTP client</p> <h2>SYNOPSIS</h2>
<p>A simple GET request:</p><pre><code>    use Hijk ();
    my $res = Hijk::request({
        method       =&gt; "GET",
        host         =&gt; "example.com",
        port         =&gt; "80",
        path         =&gt; "/flower",
        query_string =&gt; "color=red"
    });
    if (exists $res-&gt;{error} and $res-&gt;{error} &amp; Hijk::Error::TIMEOUT) {
        die "Oh noes we had some sort of timeout";
    }
    die "Expecting an 'OK' response" unless $res-&gt;{status} == 200;
    say $res-&gt;{body};</code></pre><p>A POST request, you have to manually set the appropriate headers, URI escape your values etc.</p><pre><code>    use Hijk ();
    use URI::Escape qw(uri_escape);
    my $res = Hijk::request({
        method       =&gt; "POST",
        host         =&gt; "example.com",
        port         =&gt; "80",
        path         =&gt; "/new",
        head         =&gt; [ "Content-Type" =&gt; "application/x-www-form-urlencoded" ],
        query_string =&gt; "type=flower&amp;bucket=the%20one%20out%20back",
        body         =&gt; "description=" . uri_escape("Another flower, let's hope it's exciting"),
    });
    die "Expecting an 'OK' response" unless $res-&gt;{status} == 200;</code></pre><h2>DESCRIPTION</h2>
<p>Hijk is a fast &amp; minimal low-level HTTP client intended to be used where you control both the client and the server, e.g. for talking to some internal service from a frontend user-facing web application.</p>
<p>It is &quot;NOT&quot; a general HTTP user agent, it doesn't support redirects, proxies, SSL and any number of other advanced HTTP features like (in roughly descending order of feature completeness) LWP::UserAgent, WWW::Curl, HTTP::Tiny, HTTP::Lite or Furl. This library is basically one step above manually talking HTTP over sockets.</p>
<p>Having said that it's lightning fast and extensively used in production at Booking.com &lt;https://www.booking.com&gt; where it's used as the go-to transport layer for talking to internal services. It uses non-blocking sockets and correctly handles all combinations of connect/read timeouts and other issues you might encounter from various combinations of parts of your system going down or becoming otherwise unavailable.</p> <h2>FUNCTION: Hijk::request( $args :HashRef ) :HashRef</h2>
<p>&quot;Hijk::request&quot; is the only function you should use. It (or anything else in this package for that matter) is not exported, so you have to use the fully qualified name.</p>
<p>It takes a &quot;HashRef&quot; of arguments and either dies or returns a &quot;HashRef&quot; as a response.</p>
<p>The &quot;HashRef&quot; argument to it must contain some of the key-value pairs from the following list. The value for &quot;host&quot; and &quot;port&quot; are mandatory, but others are optional with default values listed below.</p>

<pre>    protocol               =&gt; &quot;HTTP/1.1&quot;, # (or &quot;HTTP/1.0&quot;)
    host                   =&gt; ...,
    port                   =&gt; ...,
    connect_timeout        =&gt; undef,
    read_timeout           =&gt; undef,
    read_length            =&gt; 10240,
    method                 =&gt; &quot;GET&quot;,
    path                   =&gt; &quot;/&quot;,
    query_string           =&gt; &quot;&quot;,
    head                   =&gt; [],
    body                   =&gt; &quot;&quot;,
    socket_cache           =&gt; \%Hijk::SOCKET_CACHE, # (undef to disable, or \my %your_socket_cache)
    on_connect             =&gt; undef, # (or sub { ... })
    parse_chunked          =&gt; 0,
    head_as_array          =&gt; 0,
    no_default_host_header =&gt; 1,
</pre>
<p>Notice how Hijk does not take a full URI string as input, you have to specify the individual parts of the URL. Users who need to parse an existing URI string to produce a request should use the URI module to do so.</p>
<p>The value of &quot;head&quot; is an &quot;ArrayRef&quot; of key-value pairs instead of a &quot;HashRef&quot;, this way you can decide in which order the headers are sent, and you can send the same header name multiple times. For example:</p>

<pre>    head =&gt; [
        &quot;Content-Type&quot; =&gt; &quot;application/json&quot;,
        &quot;X-Requested-With&quot; =&gt; &quot;Hijk&quot;,
    ]
</pre>
<p>Will produce these request headers:</p>

<pre>    Content-Type: application/json
    X-Requested-With: Hijk
</pre>
<p>In addition Hijk will provide a &quot;Host&quot; header for you by default with the &quot;host&quot; value you pass to &quot;request()&quot;. To suppress this (e.g. to send custom &quot;Host&quot; requests) pass a true value to the &quot;no_default_host_header&quot; option and provide your own &quot;Host&quot; header in the &quot;head&quot; &quot;ArrayRef&quot; (or don't, if you want to construct a &quot;Host&quot;-less request knock yourself out...).</p>
<p>Hijk doesn't escape any values for you, it just passes them through as-is. You can easily produce invalid requests if e.g. any of these strings contain a newline, or aren't otherwise properly escaped.</p>
<p>The value of &quot;connect_timeout&quot; or &quot;read_timeout&quot; is in floating point seconds, and is used as the time limit for connecting to the host, and reading the response back from it, respectively. The default value for both is &quot;undef&quot;, meaning no timeout limit. If you don't supply these timeouts and the host really is unreachable or slow, we'll reach the TCP timeout limit before returning some other error to you.</p>
<p>The default &quot;protocol&quot; is &quot;HTTP/1.1&quot;, but you can also specify &quot;HTTP/1.0&quot;. The advantage of using &quot;HTTP/1.1&quot; is support for keep-alive, which matters a lot in environments where the connection setup represents non-trivial overhead. Sometimes that overhead is negligible (e.g. on Linux talking to an nginx on the local network), and keeping open connections down and reducing complexity is more important, in those cases you can either use &quot;HTTP/1.0&quot;, or specify &quot;Connection: close&quot; in the request, but just using &quot;HTTP/1.0&quot; is an easy way to accomplish the same thing.</p>
<p>By default we will provide a &quot;socket_cache&quot; for you which is a global singleton that we maintain keyed on &quot;join($;, $$, $host, $port)&quot;. Alternatively you can pass in &quot;socket_cache&quot; hash of your own which we'll use as the cache. To completely disable the cache pass in &quot;undef&quot;.</p>
<p>The optional &quot;on_connect&quot; callback is intended to be used for you to figure out from production traffic what you should set the &quot;connect_timeout&quot;. I.e. you can start a timer when you call &quot;Hijk::request()&quot; that you end when &quot;on_connect&quot; is called, that's how long it took us to get a connection. If you start another timer in that callback that you end when &quot;Hijk::request()&quot; returns to you that'll give you how long it took to send/receive data after we constructed the socket, i.e. it'll help you to tweak your &quot;read_timeout&quot;. The &quot;on_connect&quot; callback is provided with no arguments, and is called in void context.</p>
<p>We have experimental support for parsing chunked responses encoding. historically Hijk didn't support this at all and if you wanted to use it with e.g. nginx you had to add &quot;chunked_transfer_encoding off&quot; to the nginx config file.</p>
<p>Since you may just want to do that instead of having Hijk do more work to parse this out with a more complex and experimental codepath you have to explicitly enable it with &quot;parse_chunked&quot;. Otherwise Hijk will die when it encounters chunked responses. The &quot;parse_chunked&quot; option may be turned on by default in the future.</p>
<p>The return value is a &quot;HashRef&quot; representing a response. It contains the following key-value pairs.</p>

<pre>    proto         =&gt; :Str
    status        =&gt; :StatusCode
    body          =&gt; :Str
    head          =&gt; :HashRef (or :ArrayRef with &quot;head_as_array&quot;)
    error         =&gt; :PositiveInt
    error_message =&gt; :Str
    errno_number  =&gt; :Int
    errno_string  =&gt; :Str
</pre>
<p>For example, to send a request to &quot;http://example.com/flower?color=red&quot;, pass the following parameters:</p>

<pre>    my $res = Hijk::request({
        host         =&gt; &quot;example.com&quot;,
        port         =&gt; &quot;80&quot;,
        path         =&gt; &quot;/flower&quot;,
        query_string =&gt; &quot;color=red&quot;
    });
    die &quot;Response is not 'OK'&quot; unless $res-&gt;{status} == 200;
</pre>
<p>Notice that you do not need to put the leading &quot;?&quot; character in the &quot;query_string&quot;. You do, however, need to properly &quot;uri_escape&quot; the content of &quot;query_string&quot;.</p>
<p>Again, Hijk doesn't escape any values for you, so these values <b>MUST</b> be properly escaped before being passed in, unless you want to issue invalid requests.</p>
<p>By default the &quot;head&quot; in the response is a &quot;HashRef&quot; rather then an &quot;ArrayRef&quot;. This makes it easier to retrieve specific header fields, but it means that we'll clobber any duplicated header names with the most recently seen header value. To get the returned headers as an &quot;ArrayRef&quot; instead specify &quot;head_as_array&quot;.</p>
<p>If you want to fiddle with the &quot;read_length&quot; value it controls how much we &quot;POSIX::read($fd, $buf, $read_length)&quot; at a time.</p>
<p>We currently don't support servers returning a http body without an accompanying &quot;Content-Length&quot; header; bodies <b>MUST</b> have a &quot;Content-Length&quot; or we won't pick them up.</p> <h2>ERROR CODES</h2>
<p>If we had a recoverable error we'll include an &quot;error&quot; key whose value is a bitfield that you can check against Hijk::Error::* constants. Those are:</p>

<pre>    Hijk::Error::CONNECT_TIMEOUT
    Hijk::Error::READ_TIMEOUT
    Hijk::Error::TIMEOUT
    Hijk::Error::CANNOT_RESOLVE
    Hijk::Error::REQUEST_SELECT_ERROR
    Hijk::Error::REQUEST_WRITE_ERROR
    Hijk::Error::REQUEST_ERROR
    Hijk::Error::RESPONSE_READ_ERROR
    Hijk::Error::RESPONSE_BAD_READ_VALUE
    Hijk::Error::RESPONSE_ERROR
</pre>
<p>In addition we might return &quot;error_message&quot;, &quot;errno_number&quot; and &quot;errno_string&quot; keys, see the discussion of &quot;Hijk::Error::REQUEST_*&quot; and &quot;Hijk::Error::RESPONSE_*&quot; errors below.</p>
<p>The &quot;Hijk::Error::TIMEOUT&quot; constant is the same as &quot;Hijk::Error::CONNECT_TIMEOUT | Hijk::Error::READ_TIMEOUT&quot;. It's there for convenience so you can do:</p>

<pre>    .. if exists $res-&gt;{error} and $res-&gt;{error} &amp; Hijk::Error::TIMEOUT;
</pre>
<p>Instead of the more verbose:</p>

<pre>    .. if exists $res-&gt;{error} and $res-&gt;{error} &amp; (Hijk::Error::CONNECT_TIMEOUT | Hijk::Error::READ_TIMEOUT)
</pre>
<p>We'll return &quot;Hijk::Error::CANNOT_RESOLVE&quot; if we can't &quot;gethostbyname()&quot; the host you've provided.</p>
<p>If we fail to do a &quot;select()&quot; or &quot;write()&quot; during when sending the response we'll return &quot;Hijk::Error::REQUEST_SELECT_ERROR&quot; or &quot;Hijk::Error::REQUEST_WRITE_ERROR&quot;, respectively. Similarly to &quot;Hijk::Error::TIMEOUT&quot; the &quot;Hijk::Error::REQUEST_ERROR&quot; constant is a union of these two, and any other request errors we might add in the future.</p>
<p>When we're getting the response back we'll return &quot;Hijk::Error::RESPONSE_READ_ERROR&quot; when we can't &quot;read()&quot; the response, and &quot;Hijk::Error::RESPONSE_BAD_READ_VALUE&quot; when the value we got from &quot;read()&quot; is 0. The &quot;Hijk::Error::RESPONSE_ERROR&quot; constant is a union of these two and any other response errors we might add in the future.</p>
<p>Some of these &quot;Hijk::Error::REQUEST_*&quot; and &quot;Hijk::Error::RESPONSE_*&quot; errors are re-thrown errors from system calls. In that case we'll also pass along &quot;error_message&quot; which is a short human readable error message about the error, as well as &quot;errno_number&quot; &amp; &quot;errno_string&quot;, which are &quot;$!+0&quot; and &quot;$!&quot; at the time we had the error.</p>
<p>Hijk might encounter other errors during the course of the request and <b>WILL</b> call &quot;die&quot; if that happens, so if you don't want your program to stop when a request like that fails wrap it in &quot;eval&quot;.</p>
<p>Having said that the point of the &quot;Hijk::Error::*&quot; interface is that all errors that happen during normal operation, i.e. making valid requests against servers where you can have issues like timeouts, network blips or the server thread on the other end being suddenly kill -9'd should be caught, categorized and returned in a structural way by Hijk.</p>
<p>We're not currently aware of any issues that occur in such normal operations that aren't classified as a &quot;Hijk::Error::*&quot;, and if we find new issues that fit the criteria above we'll likely just make a new &quot;Hijk::Error::*&quot; for it.</p>
<p>We're just not trying to guarantee that the library can never &quot;die&quot;, and aren't trying to catch truly exceptional issues like e.g. &quot;fcntl()&quot; failing on a valid socket.</p> <h2>AUTHORS</h2>
<p>Kang-min Liu &lt;gugod@gugod.org&gt;</p>
<p>AEvar Arnfjoerd` Bjarmason &lt;avar@cpan.org&gt;</p>
<p>Borislav Nikolov &lt;jack@sofialondonmoskva.com&gt;</p>
<p>Damian Gryski &lt;damian@gryski.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013- Kang-min Liu &quot;&lt;gugod@gugod.org&gt;&quot;.</p> <h2>LICENCE</h2>
<p>The MIT License</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
