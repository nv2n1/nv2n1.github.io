---
title: "Protocol::HTTP2::Server(3)"
name: "protocol-http2-server"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-http2-server/"
description: "Protocol::HTTP2::Server – HTTP/2 server"
---

<p>Protocol::HTTP2::Server – HTTP/2 server</p> <h2>SYNOPSIS</h2>
<pre><code>    use Protocol::HTTP2::Server;
    # You must create tcp server yourself
    use AnyEvent;
    use AnyEvent::Socket;
    use AnyEvent::Handle;
    my $w = AnyEvent-&gt;condvar;
    # Plain-text HTTP/2 connection
    tcp_server 'localhost', 8000, sub {
        my ( $fh, $peer_host, $peer_port ) = @_;
        my $handle;
        $handle = AnyEvent::Handle-&gt;new(
            fh       =&gt; $fh,
            autocork =&gt; 1,
            on_error =&gt; sub {
                $_[0]-&gt;destroy;
                print "connection error\n";
            },
            on_eof =&gt; sub {
                $handle-&gt;destroy;
            }
        );
        # Create Protocol::HTTP2::Server object
        my $server;
        $server = Protocol::HTTP2::Server-&gt;new(
            on_request =&gt; sub {
                my ( $stream_id, $headers, $data ) = @_;
                my $message = "hello, world!";
                # Response to client
                $server-&gt;response(
                    ':status' =&gt; 200,
                    stream_id =&gt; $stream_id,
                    # HTTP/1.1 Headers
                    headers   =&gt; [
                        'server'         =&gt; 'perl-Protocol-HTTP2/0.13',
                        'content-length' =&gt; length($message),
                        'cache-control'  =&gt; 'max-age=3600',
                        'date'           =&gt; 'Fri, 18 Apr 2014 07:27:11 GMT',
                        'last-modified'  =&gt; 'Thu, 27 Feb 2014 10:30:37 GMT',
                    ],
                    # Content
                    data =&gt; $message,
                );
            },
        );
        # First send settings to peer
        while ( my $frame = $server-&gt;next_frame ) {
            $handle-&gt;push_write($frame);
        }
        # Receive clients frames
        # Reply to client
        $handle-&gt;on_read(
            sub {
                my $handle = shift;
                $server-&gt;feed( $handle-&gt;{rbuf} );
                $handle-&gt;{rbuf} = undef;
                while ( my $frame = $server-&gt;next_frame ) {
                    $handle-&gt;push_write($frame);
                }
                $handle-&gt;push_shutdown if $server-&gt;shutdown;
            }
        );
    };
    $w-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>Protocol::HTTP2::Server is HTTP/2 server library. It's intended to make http2-server implementations on top of your favorite event loop.</p>
<p>See also Shuvgey &lt;https://github.com/vlet/Shuvgey&gt; - AnyEvent HTTP/2 Server for PSGI based on Protocol::HTTP2::Server.</p> <h3>METHODS</h3>
<p><i>new</i></p>
<p>Initialize new server object</p>

<pre>    my $server = Protocol::HTTP2::Client-&gt;new( %options );
</pre>
<p>Available options:</p>
<dl> 
<dt>on_request =&gt; sub {...}</dt> 
<dd>Callback invoked when receiving client's requests  <pre>    on_request =&gt; sub {
        # Stream ID, headers array reference and body of request
        my ( $stream_id, $headers, $data ) = @_;
        my $message = &quot;hello, world!&quot;;
        $server-&gt;response(
            ':status' =&gt; 200,
            stream_id =&gt; $stream_id,
            headers   =&gt; [
                'server'         =&gt; 'perl-Protocol-HTTP2/0.13',
                'content-length' =&gt; length($message),
            ],
            data =&gt; $message,
        );
        ...
    },
    </pre> </dd> 
<dt>upgrade =&gt; 0|1</dt> 
<dd>Use HTTP/1.1 Upgrade to upgrade protocol from HTTP/1.1 to HTTP/2. Upgrade possible only on plain (non-tls) connection. <p>See Starting HTTP/2 for &quot;http&quot; URIs &lt;https://tools.ietf.org/html/rfc7540#section-3.2&gt;</p> </dd> 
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
<p><i>response</i></p>
<p>Prepare response</p>

<pre>    my $message = &quot;hello, world!&quot;;
    $server-&gt;response(
        # HTTP/2 status
        ':status' =&gt; 200,
        # Stream ID
        stream_id =&gt; $stream_id,
        # HTTP/1.1 headers
        headers   =&gt; [
            'server'         =&gt; 'perl-Protocol-HTTP2/0.01',
            'content-length' =&gt; length($message),
        ],
        # Body of response
        data =&gt; $message,
    );
</pre>
<p><i>response_stream</i></p>
<p>If body of response is not yet ready or server will stream data</p>

<pre>    # P::H::Server::Stream object
    my $server_stream;
    $server_stream = $server-&gt;response_stream(
        # HTTP/2 status
        ':status' =&gt; 200,
        # Stream ID
        stream_id =&gt; $stream_id,
        # HTTP/1.1 headers
        headers   =&gt; [
            'server'         =&gt; 'perl-Protocol-HTTP2/0.01',
        ],
        # Callback if client abort this stream
        on_cancel =&gt; sub {
            ...
        }
    );
    # Send partial data
    $server_stream-&gt;send($chunk_of_data);
    $server_stream-&gt;send($chunk_of_data);
    ## 3 ways to finish stream:
    #
    # The best: send last chunk and close stream in one action
    $server_stream-&gt;last($chunk_of_data);
    # Close the stream (will send empty frame)
    $server_stream-&gt;close();
    # Destroy object (will send empty frame)
    undef $server_stream
</pre>
<p><i>push</i></p>
<p>Prepare Push Promise. See Server Push &lt;https://tools.ietf.org/html/rfc7540#section-8.2&gt;</p>

<pre>    # Example of push inside of on_request callback
    on_request =&gt; sub {
        my ( $stream_id, $headers, $data ) = @_;
        my %h = (@$headers);
        # Push promise (must be before response)
        if ( $h{':path'} eq '/index.html' ) {
            # index.html contain styles.css resource, so server can push
            # &quot;/style.css&quot; to client before it request it to increase speed
            # of loading of whole page
            $server-&gt;push(
                ':authority' =&gt; 'localhost:8000',
                ':method'    =&gt; 'GET',
                ':path'      =&gt; '/style.css',
                ':scheme'    =&gt; 'http',
                stream_id    =&gt; $stream_id,
            );
        }
        $server-&gt;response(...);
        ...
    }
</pre>
<p><i>shutdown</i></p>
<p>Get connection status:</p>
<dl> 
<dt>0 - active</dt> 
 
<dt>1 - closed (you can terminate connection)</dt> 

</dl>
<p><i>next_frame</i></p>
<p>get next frame to send over connection to client. Returns:</p>
<dl> 
<dt>undef - on error</dt> 
 
<dt>0 - nothing to send</dt> 
 
<dt>binary string - encoded frame</dt> 

</dl>

<pre>    # Example
    while ( my $frame = $server-&gt;next_frame ) {
        syswrite $fh, $frame;
    }
</pre>
<p><i>feed</i></p>
<p>Feed decoder with chunks of client's request</p>

<pre>    sysread $fh, $binary_data, 4096;
    $server-&gt;feed($binary_data);
</pre>
<p><i>ping</i></p>
<p>Send ping frame to client (to keep connection alive)</p>

<pre>    $server-&gt;ping
</pre>
<p>or</p>

<pre>    $server-&gt;ping($payload);
</pre>
<p>Payload can be arbitrary binary string and must contain 8 octets. If payload argument is omitted server will send random data.</p>
