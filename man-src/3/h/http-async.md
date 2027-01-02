---
title: "HTTP::Async(3)"
name: "http-async"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-async/"
description: "HTTP::Async – process multiple HTTP requests in parallel without blocking."
---

<p>HTTP::Async – process multiple HTTP requests in parallel without blocking.</p> <h2>SYNOPSIS</h2>
<p>Create an object and add some requests to it:</p><pre><code>    use HTTP::Async;
    my $async = HTTP::Async-&gt;new;
    
    # create some requests and add them to the queue.
    $async-&gt;add( HTTP::Request-&gt;new( GET =&gt; 'http://www.perl.org/'         ) );
    $async-&gt;add( HTTP::Request-&gt;new( GET =&gt; 'http://www.ecclestoad.co.uk/' ) );</code></pre><p>and then EITHER process the responses as they come back:</p><pre><code>    while ( my $response = $async-&gt;wait_for_next_response ) {
        # Do some processing with $response
    }</code></pre><p>OR do something else if there is no response ready:</p><pre><code>    while ( $async-&gt;not_empty ) {
        if ( my $response = $async-&gt;next_response ) {
            # deal with $response
        } else {
            # do something else
        }
    }</code></pre><p>OR just use the async object to fetch stuff in the background and deal with the responses at the end.</p><pre><code>    # Do some long code...
    for ( 1 .. 100 ) {
      some_function();
      $async-&gt;poke;            # lets it check for incoming data.
    }
    while ( my $response = $async-&gt;wait_for_next_response ) {
        # Do some processing with $response
    }</code></pre><h2>DESCRIPTION</h2>
<p>Although using the conventional &quot;LWP::UserAgent&quot; is fast and easy it does have some drawbacks - the code execution blocks until the request has been completed and it is only possible to process one request at a time. &quot;HTTP::Async&quot; attempts to address these limitations.</p>
<p>It gives you a 'Async' object that you can add requests to, and then get the requests off as they finish. The actual sending and receiving of the requests is abstracted. As soon as you add a request it is transmitted, if there are too many requests in progress at the moment they are queued. There is no concept of starting or stopping - it runs continuously.</p>
<p>Whilst it is waiting to receive data it returns control to the code that called it meaning that you can carry out processing whilst fetching data from the network. All without forking or threading - it is actually done using &quot;select&quot; lists.</p> <h2>Default settings:</h2>
<p>There are a number of default settings that should be suitable for most uses. However in some circumstances you might wish to change these.</p>

<pre>            slots:  20
          timeout:  180 (seconds)
 max_request_time:  300 (seconds)
    max_redirect:   7
    poll_interval:  0.05 (seconds)
       proxy_host:  ''
       proxy_port:  ''
       local_addr:  ''
       local_port:  ''
       ssl_options: {}
       cookie_jar:  undef
       peer_addr:   ''
</pre>
<p>If defined, is expected to be similar to &quot;HTTP::Cookies&quot;, with extract_cookies and add_cookie_header methods.</p>
<p>The option max_redirects has been renamed to max_redirect to be consistent with LWP::UserAgent, although max_redirects still works.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $async = HTTP::Async-&gt;new( %args );
</pre>
<p>Creates a new HTTP::Async object and sets it up. Variations from the default can be set by passing them in as %args.</p> <h3>slots, timeout, max_request_time, poll_interval, max_redirect, proxy_host, proxy_port, local_addr, local_port, ssl_options, cookie_jar, peer_addr</h3>
<pre>    $old_value = $async-&gt;slots;
    $new_value = $async-&gt;slots( $new_value );
</pre>
<p>Get/setters for the $async objects config settings. Timeout is for inactivity and is in seconds.</p>
<p>Slots is the maximum number of parallel requests to make.</p> <h3>add</h3>
<pre>    my @ids      = $async-&gt;add(@requests);
    my $first_id = $async-&gt;add(@requests);
</pre>
<p>Adds requests to the queues. Each request is given an unique integer id (for this $async) that can be used to track the requests if needed. If called in list context an array of ids is returned, in scalar context the id of the first request added is returned.</p> <h3>add_with_opts</h3>
<pre>    my $id = $async-&gt;add_with_opts( $request, \%opts );
</pre>
<p>This method lets you add a single request to the queue with options that differ from the defaults. For example you might wish to set a longer timeout or to use a specific proxy. Returns the id of the request.</p>
<p>The method croaks when passed an invalid option.</p> <h3>poke</h3>
<pre>    $async-&gt;poke;
</pre>
<p>At fairly frequent intervals some housekeeping needs to performed - such as reading received data and starting new requests. Calling &quot;poke&quot; lets the object do this and then return quickly. Usually you will not need to use this as most other methods do it for you.</p>
<p>You should use &quot;poke&quot; if your code is spending time elsewhere (ie not using the async object) to allow it to keep the data flowing over the network. If it is not used then the buffers may fill up and completed responses will not be replaced with new requests.</p> <h3>next_response</h3>
<pre>    my $response          = $async-&gt;next_response;
    my ( $response, $id ) = $async-&gt;next_response;
</pre>
<p>Returns the next response (as a HTTP::Response object) that is waiting, or returns undef if there is none. In list context it returns a (response, id) pair, or an empty list if none. Does not wait for a response so returns very quickly.</p> <h3>wait_for_next_response</h3>
<pre>    my $response          = $async-&gt;wait_for_next_response( 3.5 );
    my ( $response, $id ) = $async-&gt;wait_for_next_response( 3.5 );
</pre>
<p>As &quot;next_response&quot; but only returns if there is a next response or the time in seconds passed in has elapsed. If no time is given then it blocks. Whilst waiting it checks the queues every c&lt;poll_interval&gt; seconds. The times can be fractional seconds.</p> <h3>to_send_count</h3>
<pre>    my $pending = $async-&gt;to_send_count;
</pre>
<p>Returns the number of items which have been added but have not yet started being processed.</p> <h3>to_return_count</h3>
<pre>    my $completed = $async-&gt;to_return_count;
</pre>
<p>Returns the number of items which have completed transferring, and are waiting to be returned by <b>next_response()</b>.</p> <h3>in_progress_count</h3>
<pre>    my $running = $async-&gt;in_progress_count;
</pre>
<p>Returns the number of items which are currently being processed asynchronously.</p> <h3>total_count</h3>
<pre>    my $total = $async-&gt;total_count;
</pre>
<p>Returns the sum of the to_send_count, in_progress_count and to_return_count.</p>
<p>This should be the total number of items which have been added that have not yet been returned by <b>next_response()</b>.</p> <h3>info</h3>
<pre>    print $async-&gt;info;
</pre>
<p>Prints a line describing what the current state is.</p> <h3>remove</h3>
<pre>    $async-&gt;remove($id);
    my $success = $async-&gt;remove($id);
</pre>
<p>Removes the item with the given id no matter which state it is currently in. Returns true if an item is removed, and false otherwise.</p> <h3>remove_all</h3>
<pre>    $async-&gt;remove_all;
    my $success = $async-&gt;remove_all;
</pre>
<p>Removes all items no matter what states they are currently in. Returns true if any items are removed, and false otherwise.</p> <h3>empty, not_empty</h3>
<pre>    while ( $async-&gt;not_empty ) { ...; }
    while (1) { ...; last if $async-&gt;empty; }
</pre>
<p>Returns true or false depending on whether there are request or responses still on the object.</p> <h3>DESTROY</h3>
<p>The destroy method croaks if an object is destroyed but is not empty. This is to help with debugging.</p> <h2>SEE ALSO</h2>
<p>HTTP::Async::Polite - a polite form of this module. Slows the scraping down by domain so that the remote server is not overloaded.</p> <h2>GOTCHAS</h2>
<p>The responses may not come back in the same order as the requests were made. For https requests to work, you must have Net::HTTPS::NB installed.</p> <h2>THANKS</h2>
<p>Egor Egorov contributed patches for proxies, catching connections that die before headers sent and more.</p>
<p>Tomohiro Ikebe from livedoor.jp submitted patches (and a test) to properly handle 304 responses.</p>
<p>Naveed Massjouni for adding the https handling code.</p>
<p>Alex Balhatchet for adding the https + proxy handling code, and for making the tests run ok in parallel.</p>
<p>Josef Toman for fixing two bugs, one related to header handling and another related to producing an absolute URL correctly.</p>
<p>Github user 'c00ler-' for adding LocalAddr and LocalPort support.</p>
<p>rt.cpan.org user 'Florian (fschlich)' for typo in documentation.</p>
<p>Heikki Vatiainen for the ssl_options support patch.</p>
<p>Daniel Lintott of the Debian Perl Group for pointing out a test failure when using a very recent version of HTTP::Server::Simple to implement t/TestServer.pm</p> <h2>BUGS AND REPO</h2>
<p>Please submit all bugs, patches etc on github</p>
<p>&lt;https://github.com/evdb/HTTP-Async&gt;</p> <h2>AUTHOR</h2>
<p>Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;.</p>
<p>&lt;http://www.ecclestoad.co.uk/&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
