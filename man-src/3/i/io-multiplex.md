---
title: "IO::Multiplex(3)"
name: "io-multiplex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-multiplex/"
description: "IO::Multiplex – Manage IO on many file handles"
---

<p>IO::Multiplex – Manage IO on many file handles</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Multiplex;
  my $mux = new IO::Multiplex;
  $mux-&gt;add($fh1);
  $mux-&gt;add(\*FH2);
  $mux-&gt;set_callback_object(...);
  $mux-&gt;listen($server_socket);
  $mux-&gt;loop;
  sub mux_input { ... }</code></pre><p>"IO::Multiplex" is designed to take the effort out of managing multiple file handles. It is essentially a really fancy front end to the "select" system call. In addition to maintaining the "select" loop, it buffers all input and output to/from the file handles. It can also accept incoming connections on one or more listen sockets.</p><h2>DESCRIPTION</h2>
<p>It is object oriented in design, and will notify you of significant events by calling methods on an object that you supply. If you are not using objects, you can simply supply &quot;__PACKAGE__&quot; instead of an object reference.</p>
<p>You may have one callback object registered for each file handle, or one global one. Possibly both -- the per-file handle callback object will be used instead of the global one.</p>
<p>Each file handle may also have a timer associated with it. A callback function is called when the timer expires.</p> <h3>Handling input on descriptors</h3>
<p>When input arrives on a file handle, the &quot;mux_input&quot; method is called on the appropriate callback object. This method is passed three arguments (in addition to the object reference itself of course):</p>
<dl> 
<dt>1.</dt> 
<dd>a reference to the mux,</dd> 
<dt>2.</dt> 
<dd>A reference to the file handle, and</dd> 
<dt>3.</dt> 
<dd>a reference to the input buffer for the file handle.</dd>
</dl>
<p>The method should remove the data that it has consumed from the reference supplied. It may leave unconsumed data in the input buffer.</p> <h3>Handling output to descriptors</h3>
<p>If &quot;IO::Multiplex&quot; did not handle output to the file handles as well as input from them, then there is a chance that the program could block while attempting to write. If you let the multiplexer buffer the output, it will write the data only when the file handle is capable of receiveing it.</p>
<p>The basic method for handing output to the multiplexer is the &quot;write&quot; method, which simply takes a file descriptor and the data to be written, like this:</p>

<pre>    $mux-&gt;write($fh, &quot;Some data&quot;);
</pre>
<p>For convenience, when the file handle is &quot;add&quot;ed to the multiplexer, it is tied to a special class which intercepts all attempts to write to the file handle. Thus, you can use print and printf to send output to the handle in a normal manner:</p>

<pre>    printf $fh &quot;%s%d%X&quot;, $foo, $bar, $baz
</pre>
<p>Unfortunately, Perl support for tied file handles is incomplete, and functions such as &quot;send&quot; cannot be supported.</p>
<p>Also, file handle object methods such as the &quot;send&quot; method of &quot;IO::Socket&quot; cannot be intercepted.</p> <h2>EXAMPLES</h2> <h3>Simple Example</h3>
<p>This is a simple telnet-like program, which demonstrates the concepts covered so far. It does not really work too well against a telnet server, but it does OK against the sample server presented further down.</p>

<pre>    use IO::Socket;
    use IO::Multiplex;
    # Create a multiplex object
    my $mux  = new IO::Multiplex;
    # Connect to the host/port specified on the command line,
    # or localhost:23
    my $sock = new IO::Socket::INET(Proto    =&gt; 'tcp',
                                    PeerAddr =&gt; shift || 'localhost',
                                    PeerPort =&gt; shift || 23)
        or die &quot;socket: $@&quot;;
    # add the relevant file handles to the mux
    $mux-&gt;add($sock);
    $mux-&gt;add(\*STDIN);
    # We want to buffer output to the terminal.  This prevents the program
    # from blocking if the user hits CTRL-S for example.
    $mux-&gt;add(\*STDOUT);
    # We're not object oriented, so just request callbacks to the
    # current package
    $mux-&gt;set_callback_object(__PACKAGE__);
    # Enter the main mux loop.
    $mux-&gt;loop;
    # mux_input is called when input is available on one of
    # the descriptors.
    sub mux_input {
        my $package = shift;
        my $mux     = shift;
        my $fh      = shift;
        my $input   = shift;
        # Figure out whence the input came, and send it on to the
        # other place.
        if ($fh == $sock) {
            print STDOUT $$input;
        } else {
            print $sock $$input;
        }
        # Remove the input from the input buffer.
        $$input = '';
    }
    # This gets called if the other end closes the connection.
    sub mux_close {
        print STDERR &quot;Connection Closed\n&quot;;
        exit;
    }
</pre> <h3>A server example</h3>
<p>Servers are just as simple to write. We just register a listen socket with the multiplex object &quot;listen&quot; method. It will automatically accept connections on it and add them to its list of active file handles.</p>
<p>This example is a simple chat server.</p>

<pre>    use IO::Socket;
    use IO::Multiplex;
    my $mux  = new IO::Multiplex;
    # Create a listening socket
    my $sock = new IO::Socket::INET(Proto     =&gt; 'tcp',
                                    LocalPort =&gt; shift || 2300,
                                    Listen    =&gt; 4)
        or die &quot;socket: $@&quot;;
    # We use the listen method instead of the add method.
    $mux-&gt;listen($sock);
    $mux-&gt;set_callback_object(__PACKAGE__);
    $mux-&gt;loop;
    sub mux_input {
        my $package = shift;
        my $mux     = shift;
        my $fh      = shift;
        my $input   = shift;
        # The handles method returns a list of references to handles which
        # we have registered, except for listen sockets.
        foreach $c ($mux-&gt;handles) {
            print $c $$input;
        }
        $$input = '';
    }
</pre> <h3>A more complex server example</h3>
<p>Let us take a look at the beginnings of a multi-user game server. We will have a Player object for each player.</p>

<pre>    # Paste the above example in here, up to but not including the
    # mux_input subroutine.
    # mux_connection is called when a new connection is accepted.
    sub mux_connection {
        my $package = shift;
        my $mux     = shift;
        my $fh      = shift;
        # Construct a new player object
        Player-&gt;new($mux, $fh);
    }
    package Player;
    my %players = ();
    sub new {
        my $package = shift;
        my $self    = bless { mux  =&gt; shift,
                              fh   =&gt; shift } =&gt; $package;
        # Register the new player object as the callback specifically for
        # this file handle.
        $self-&gt;{mux}-&gt;set_callback_object($self, $self-&gt;{fh});
        print $self-&gt;{fh}
            &quot;Greetings, Professor.  Would you like to play a game?\n&quot;;
        # Register this player object in the main list of players
        $players{$self} = $self;
        $mux-&gt;set_timeout($self-&gt;{fh}, 1);
    }
    sub players { return values %players; }
    sub mux_input {
        my $self = shift;
        shift; shift;         # These two args are boring
        my $input = shift;    # Scalar reference to the input
        # Process each line in the input, leaving partial lines
        # in the input buffer
        while ($$input =~ s/^(.*?)\n//) {
            $self-&gt;process_command($1);
        }
    }
    sub mux_close {
       my $self = shift;
       # Player disconnected;
       # [Notify other players or something...]
       delete $players{$self};
    }
    # This gets called every second to update player info, etc...
    sub mux_timeout {
        my $self = shift;
        my $mux  = shift;
        $self-&gt;heartbeat;
        $mux-&gt;set_timeout($self-&gt;{fh}, 1);
    }
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Construct a new &quot;IO::Multiplex&quot; object.</p>

<pre>    $mux = new IO::Multiplex;
</pre> <h3>listen</h3>
<p>Add a socket to be listened on. The socket should have had the &quot;bind&quot; and &quot;listen&quot; system calls already applied to it. The &quot;IO::Socket&quot; module will do this for you.</p>

<pre>    $socket = new IO::Socket::INET(Listen =&gt; ..., LocalAddr =&gt; ...);
    $mux-&gt;listen($socket);
</pre>
<p>Connections will be automatically accepted and &quot;add&quot;ed to the multiplex object. &quot;The mux_connection&quot; callback method will also be called.</p> <h3>add</h3>
<p>Add a file handle to the multiplexer.</p>

<pre>    $mux-&gt;add($fh);
</pre>
<p>As a side effect, this sets non-blocking mode on the handle, and disables STDIO buffering. It also ties it to intercept output to the handle.</p> <h3>remove</h3>
<p>Removes a file handle from the multiplexer. This also unties the handle. It does not currently turn STDIO buffering back on, or turn off non-blocking mode.</p>

<pre>    $mux-&gt;remove($fh);
</pre> <h3>set_callback_object</h3>
<p>Set the object on which callbacks are made. If you are not using objects, you can specify the name of the package into which the method calls are to be made.</p>
<p>If a file handle is supplied, the callback object is specific for that handle:</p>

<pre>    $mux-&gt;set_callback_object($object, $fh);
</pre>
<p>Otherwise, it is considered a default callback object, and is used when events occur on a file handle that does not have its own callback object.</p>

<pre>    $mux-&gt;set_callback_object(__PACKAGE__);
</pre>
<p>The previously registered object (if any) is returned.</p>
<p>See also the CALLBACK INTERFACE section.</p> <h3>kill_output</h3>
<p>Remove any pending output on a file descriptor.</p>

<pre>    $mux-&gt;kill_output($fh);
</pre> <h3>outbuffer</h3>
<p>Return or set the output buffer for a descriptor</p>

<pre>    $output = $mux-&gt;outbuffer($fh);
    $mux-&gt;outbuffer($fh, $output);
</pre> <h3>inbuffer</h3>
<p>Return or set the input buffer for a descriptor</p>

<pre>    $input = $mux-&gt;inbuffer($fh);
    $mux-&gt;inbuffer($fh, $input);
</pre> <h3>set_timeout</h3>
<p>Set the timer for a file handle. The timeout value is a certain number of seconds in the future, after which the &quot;mux_timeout&quot; callback is called.</p>
<p>If the &quot;Time::HiRes&quot; module is installed, the timers may be specified in fractions of a second.</p>
<p>Timers are not reset automatically.</p>

<pre>    $mux-&gt;set_timeout($fh, 23.6);
</pre>
<p>Use &quot;$mux-&gt;set_timeout($fh, undef)&quot; to cancel a timer.</p> <h3>handles</h3>
<p>Returns a list of handles that the &quot;IO::Multiplex&quot; object knows about, excluding listen sockets.</p>

<pre>    @handles = $mux-&gt;handles;
</pre> <h3>loop</h3>
<p>Enter the main loop and start processing IO events.</p>

<pre>    $mux-&gt;loop;
</pre> <h3>endloop</h3>
<p>Prematurly terminate the loop. The loop will automatically terminate when there are no remaining descriptors to be watched.</p>

<pre>    $mux-&gt;endloop;
</pre> <h3>udp_peer</h3>
<p>Get peer endpoint of where the last udp packet originated.</p>

<pre>    $saddr = $mux-&gt;udp_peer($fh);
</pre> <h3>is_udp</h3>
<p>Sometimes UDP packets require special attention. This method will tell if a file handle is of type UDP.</p>

<pre>    $is_udp = $mux-&gt;is_udp($fh);
</pre> <h3>write</h3>
<p>Send output to a file handle.</p>

<pre>    $mux-&gt;write($fh, &quot;'ere I am, JH!\n&quot;);
</pre> <h3>shutdown</h3>
<p>Shut down a socket for reading or writing or both. See the &quot;shutdown&quot; Perl documentation for further details.</p>
<p>If the shutdown is for reading, it happens immediately. However, shutdowns for writing are delayed until any pending output has been successfully written to the socket.</p>

<pre>    $mux-&gt;shutdown($socket, 1);
</pre> <h3>close</h3>
<p>Close a handle. Always use this method to close a handle that is being watched by the multiplexer.</p>

<pre>    $mux-&gt;close($fh);
</pre> <h2>CALLBACK INTERFACE</h2>
<p>Callback objects should support the following interface. You do not have to provide all of these methods, just provide the ones you are interested in.</p>
<p>All methods receive a reference to the callback object (or package) as their first argument, in the traditional object oriented way. References to the &quot;IO::Multiplex&quot; object and the relevant file handle are also provided. This will be assumed in the method descriptions.</p> <h3>mux_input</h3>
<p>Called when input is ready on a descriptor. It is passed a reference to the input buffer. It should remove any input that it has consumed, and leave any partially received data in the buffer.</p>

<pre>    sub mux_input {
        my $self = shift;
        my $mux  = shift;
        my $fh   = shift;
        my $data = shift;
        # Process each line in the input, leaving partial lines
        # in the input buffer
        while ($$data =~ s/^(.*?\n)//) {
            $self-&gt;process_command($1);
        }
    }
</pre> <h3>mux_eof</h3>
<p>This is called when an end-of-file condition is present on the descriptor. This is does not nessecarily mean that the descriptor has been closed, as the other end of a socket could have used &quot;shutdown&quot; to close just half of the socket, leaving us free to write data back down the still open half. Like mux_input, it is also passed a reference to the input buffer. It should consume the entire buffer or else it will just be lost.</p>
<p>In this example, we send a final reply to the other end of the socket, and then shut it down for writing. Since it is also shut down for reading (implicly by the EOF condition), it will be closed once the output has been sent, after which the mux_close callback will be called.</p>

<pre>    sub mux_eof {
        my $self = shift;
        my $mux  = shift;
        my $fh   = shift;
        print $fh &quot;Well, goodbye then!\n&quot;;
        $mux-&gt;shutdown($fh, 1);
    }
</pre> <h3>mux_close</h3>
<p>Called when a handle has been completely closed. At the time that &quot;mux_close&quot; is called, the handle will have been removed from the multiplexer, and untied.</p> <h3>mux_outbuffer_empty</h3>
<p>Called after all pending output has been written to the file descriptor.</p> <h3>mux_connection</h3>
<p>Called upon a new connection being accepted on a listen socket.</p> <h3>mux_timeout</h3>
<p>Called when a timer expires.</p> <h2>AUTHOR</h2>
<p>Copyright 1999 Bruce J Keeler &lt;bruce@gridpoint.com&gt;</p>
<p>Copyright 2001-2008 Rob Brown &lt;bbb@cpan.org&gt;</p>
<p>Released under the same terms as Perl itself.</p>
<p>$Id: Multiplex.pm,v 1.45 2015/04/09 21:27:54 rob Exp $</p>
