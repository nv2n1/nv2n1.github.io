---
title: "Protocol::HTTP2::Client(3)"
name: "protocol-http2-client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-http2-client/"
description: "Protocol::HTTP2::Client – HTTP/2 client"
---

<p>Protocol::HTTP2::Client – HTTP/2 client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Protocol::HTTP2::Client;
    # Create client object
    my $client = Protocol::HTTP2::Client-&gt;new;
    # Prepare first request
    $client-&gt;request(
        # HTTP/2 headers
        ':scheme'    =&gt; 'http',
        ':authority' =&gt; 'localhost:8000',
        ':path'      =&gt; '/',
        ':method'    =&gt; 'GET',
        # HTTP/1.1 headers
        headers      =&gt; [
            'accept'     =&gt; '*/*',
            'user-agent' =&gt; 'perl-Protocol-HTTP2/0.13',
        ],
        # Callback when receive server's response
        on_done =&gt; sub {
            my ( $headers, $data ) = @_;
            ...
        },
    );
    # Protocol::HTTP2 is just HTTP/2 protocol decoder/encoder
    # so you must create connection yourself
    use AnyEvent;
    use AnyEvent::Socket;
    use AnyEvent::Handle;
    my $w = AnyEvent-&gt;condvar;
    # Plain-text HTTP/2 connection
    tcp_connect 'localhost', 8000, sub {
        my ($fh) = @_ or die "connection failed: $!\n";
        
        my $handle;
        $handle = AnyEvent::Handle-&gt;new(
            fh       =&gt; $fh,
            autocork =&gt; 1,
            on_error =&gt; sub {
                $_[0]-&gt;destroy;
                print "connection error\n";
                $w-&gt;send;
            },
            on_eof =&gt; sub {
                $handle-&gt;destroy;
                $w-&gt;send;
            }
        );
        # First write preface to peer
        while ( my $frame = $client-&gt;next_frame ) {
            $handle-&gt;push_write($frame);
        }
        # Receive servers frames
        # Reply to server
        $handle-&gt;on_read(
            sub {
                my $handle = shift;
                $client-&gt;feed( $handle-&gt;{rbuf} );
                $handle-&gt;{rbuf} = undef;
                while ( my $frame = $client-&gt;next_frame ) {
                    $handle-&gt;push_write($frame);
                }
                # Terminate connection if all done
                $handle-&gt;push_shutdown if $client-&gt;shutdown;
            }
        );
    };
    $w-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>Protocol::HTTP2::Client is HTTP/2 client library. It's intended to make http2-client implementations on top of your favorite event-loop.</p> <h3>METHODS</h3>
<p><i>new</i></p>
<p>Initialize new client object</p>

<pre>    my $client = Protocol::HTTP2::Client-&gt;new( %options );
</pre>
<p>Available options:</p>
<dl> 
<dt>on_push =&gt; sub {...}</dt> 
<dd>If server send push promise this callback will be invoked  <pre>    on_push =&gt; sub {
        # received PUSH PROMISE headers
        my $pp_header = shift;
        ...
    
        # if we want reject this push
        # return undef
    
        # if we want to accept pushed resource
        # return callback to receive data
        return sub {
            my ( $headers, $data ) = @_;
            ...
        }
    },
    </pre> </dd> 
<dt>upgrade =&gt; 0|1</dt> 
<dd>Use HTTP/1.1 Upgrade to upgrade protocol from HTTP/1.1 to HTTP/2. Upgrade possible only on plain (non-tls) connection. Default value is 0. <p>See Starting HTTP/2 for &quot;http&quot; URIs &lt;https://tools.ietf.org/html/rfc7540#section-3.2&gt;</p> </dd> 
<dt>keepalive =&gt; 0|1</dt> 
<dd>Keep connection alive after requests. Default value is 0. Don't forget to explicitly call close method if set this to true.</dd> 
<dt>on_error =&gt; sub {...}</dt> 
<dd>Callback invoked on protocol errors  <pre>    on_error =&gt; sub {
        my $error = shift;
        ...
    },
    </pre> </dd> 
<dt>on_change_state =&gt; sub {...}</dt> 
<dd>Callback invoked every time when http/2 streams change their state. See Stream States &lt;https://tools.ietf.org/html/rfc7540#section-5.1&gt;  <pre>    on_change_state =&gt; sub {
        my ( $stream_id, $previous_state, $current_state ) = @_;
        ...
    },
    </pre> </dd>
</dl>
<p><i>request</i></p>
<p>Prepare HTTP/2 request.</p>

<pre>    $client-&gt;request(
        # HTTP/2 headers
        ':scheme'    =&gt; 'http',
        ':authority' =&gt; 'localhost:8000',
        ':path'      =&gt; '/items',
        ':method'    =&gt; 'POST',
        # HTTP/1.1 headers
        headers      =&gt; [
            'content-type' =&gt; 'application/x-www-form-urlencoded',
            'user-agent' =&gt; 'perl-Protocol-HTTP2/0.06',
        ],
        # Callback when receive server's response
        on_done =&gt; sub {
            my ( $headers, $data ) = @_;
            ...
        },
        # Callback when receive stream reset
        on_error =&gt; sub {
            my $error_code = shift;
        },
        # Body of POST request
        data =&gt; &quot;hello=world&amp;test=done&quot;,
    );
</pre>
<p>You can chaining request one by one:</p>

<pre>    $client-&gt;request( 1-st request )-&gt;request( 2-nd request );
</pre>
<p>Available callbacks:</p>
<dl> 
<dt>on_done =&gt; sub {...}</dt> 
<dd>Invoked when full servers response is available  <pre>    on_done =&gt; sub {
        my ( $headers, $data ) = @_;
        ...
    },
    </pre> </dd> 
<dt>on_headers =&gt; sub {...}</dt> 
<dd>Invoked as soon as headers have been successfully received from the server  <pre>    on_headers =&gt; sub {
        my $headers = shift;
        ...
        # if we want reject any data
        # return undef
        # continue
        return 1
    }
    </pre> </dd> 
<dt>on_data =&gt; sub {...}</dt> 
<dd>If specified all data will be passed to this callback instead if on_done. on_done will receive empty string.  <pre>    on_data =&gt; sub {
        my ( $partial_data, $headers ) = @_;
        ...
        # if we want cancel download
        # return undef
        # continue downloading
        return 1
    }
    </pre> </dd> 
<dt>on_error =&gt; sub {...}</dt> 
<dd>Callback invoked on stream errors  <pre>    on_error =&gt; sub {
        my $error = shift;
        ...
    }
    </pre> </dd>
</dl>
<p><i>keepalive</i></p>
<p>Keep connection alive after requests</p>

<pre>    my $bool = $client-&gt;keepalive;
    $client = $client-&gt;keepalive($bool);
</pre>
<p><i>shutdown</i></p>
<p>Get connection status:</p>
<dl> 
<dt>0 - active</dt> 
 
<dt>1 - closed (you can terminate connection)</dt> 

</dl>
<p><i>close</i></p>
<p>Explicitly close connection (send GOAWAY frame). This is required if client has keepalive option enabled.</p>
<p><i>next_frame</i></p>
<p>get next frame to send over connection to server. Returns:</p>
<dl> 
<dt>undef - on error</dt> 
 
<dt>0 - nothing to send</dt> 
 
<dt>binary string - encoded frame</dt> 

</dl>

<pre>    # Example
    while ( my $frame = $client-&gt;next_frame ) {
        syswrite $fh, $frame;
    }
</pre>
<p><i>feed</i></p>
<p>Feed decoder with chunks of server's response</p>

<pre>    sysread $fh, $binary_data, 4096;
    $client-&gt;feed($binary_data);
</pre>
<p><i>ping</i></p>
<p>Send ping frame to server (to keep connection alive)</p>

<pre>    $client-&gt;ping
</pre>
<p>or</p>

<pre>    $client-&gt;ping($payload);
</pre>
<p>Payload can be arbitrary binary string and must contain 8 octets. If payload argument is omitted client will send random data.</p>
