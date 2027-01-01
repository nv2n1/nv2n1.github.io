---
title: "Net::Server::Multiplex(3)"
name: "net-server-multiplex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-multiplex/"
description: "Net::Server::Multiplex – Multiplex several connections within one process"
---

<p>Net::Server::Multiplex – Multiplex several connections within one process</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyPlexer;
    use base qw(Net::Server::Multiplex);
    sub mux_input {
        #...code...
    }
    __PACKAGE__-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This personality is designed to handle multiple connections all within one process. It should only be used with protocols that are guaranteed to be able to respond quickly on a packet by packet basis. If determining a response could take a while or an unknown period of time, all other connections established will block until the response completes. If this condition might ever occur, this personality should probably not be used.</p>
<p>This takes some nice features of Net::Server (like the server listen socket setup, configuration file processing, safe signal handling, convenient inet style STDIN/STDOUT handling, logging features, deamonization and pid tracking, and restartability -SIGHUP) and some nice features of IO::Multiplex (automatic buffered IO and per-file-handle objects) and combines them for an easy-to-use interface.</p>
<p>See examples/samplechat.pl distributed with Net::Server for a simple chat server that uses several of these features.</p> <h2>PROCESS FLOW</h2>
<p>The process flow is written in an open, easy to override, easy to hook, fashion. The basic flow is shown below.</p>

<pre>    $self-&gt;configure_hook;
    $self-&gt;configure(@_);
    $self-&gt;post_configure;
    $self-&gt;post_configure_hook;
    $self-&gt;pre_bind;
    $self-&gt;bind;
    if (Restarting server) {
        $self-&gt;restart_open_hook();
    }
    $self-&gt;post_bind_hook;
    $self-&gt;post_bind;
    $self-&gt;pre_loop_hook;
    $self-&gt;loop; # This basically just runs IO::Multiplex::loop
    # For routines inside a $self-&gt;loop
    # See CLIENT PROCESSING below
    $self-&gt;pre_server_close_hook;
    $self-&gt;post_child_cleanup_hook;
    $self-&gt;server_close;
    if (Restarting server) {
        $self-&gt;restart_close_hook();
        $self-&gt;hup_server;
        # Redo process again starting with configure_hook
  }
</pre>
<p>The server then exits.</p> <h2>CLIENT PROCESSING</h2>
<p>The following represents the client processing program flow:</p>

<pre>    $self-&gt;{server}-&gt;{client} = Net::Server::Proto::TCP-&gt;accept();  # NOTE: Multiplexed with mux_input() below
    if (check_for_dequeue seconds have passed) {
        $self-&gt;run_dequeue();
    }
    $self-&gt;get_client_info;
    $self-&gt;post_accept_hook; # Net::Server style
    if ($self-&gt;allow_deny
        &amp;&amp; $self-&gt;allow_deny_hook) {
      # (Net::Server style $self-&gt;process_request() is never called.)
      # A unique client specific object is created
      # for all mux_* methods from this point on.
      $self = __PACKAGE__-&gt;new($self, client);
      $self-&gt;mux_connection; # IO::Multiplex style
      for (every packet received) {
        $self-&gt;mux_input;  # NOTE: Multiplexed with accept() above
      }
    } else {
      $self-&gt;request_denied_hook;
      # Notice that if either allow_deny or allow_deny_hook fails, then
      # new(), mux_connection(), and mux_input() will never be called.
      # mux_eof() and mux_close() will still be called, but using a
      # common listen socket callback object instead of a unique client
      # specific object.
    }
    $self-&gt;mux_eof;
    $self-&gt;post_process_request_hook;
    $self-&gt;mux_close;
</pre>
<p>This process then loops multiplexing between the <b>accept()</b> for the next connection and <b>mux_input()</b> when input arrives to avoid blocking either one.</p> <h2>HOOKS</h2>
<p>The *_hook methods mentioned above are meant to be overridden with your own subroutines if you desire to provide additional functionality.</p>
<p>The <b>loop()</b> method of Net::Server has been overridden to run the loop routine of IO::Multiplex instead. The Net::Server methods may access the IO::Multiplex object at &quot;$self-&gt;{mux}&quot; if desired. The IO::Multiplex methods may access the Net::Server object at &quot;$self-&gt;{net_server}&quot; if desired.</p>
<p>The <b>process_request()</b> method is never used with this personality.</p>
<p>The other Net::Server hooks and methods should work the same.</p>
<dl> 
<dt>&quot;$self-&gt;run_dequeue()&quot;</dt> 
<dd>This hook only gets called in conjunction with the check_for_dequeue setting. It will run every check_for_dequeue seconds. Since no forking is done, this hook should run fast in order to prevent blocking the rest of the processing.</dd>
</dl> <h2>TIMEOUTS</h2> <h3>set_timeout</h3>
<p>To utilize the optional timeout feature of IO::Multiplex, you need to specify a timeout by using the set_timeout method.</p>
<p>$self-&gt;{net_server}-&gt;{mux}-&gt;set_timeout($fh, $seconds_from_now);</p>
<p>$fh may be either a client socket or a listen socket file descriptor within the mux. $seconds_from_now may be fractional to achieve more precise timeouts. This is used in conjunction with mux_timeout, which you should define yourself.</p> <h3>mux_timeout</h3>
<p>The main <b>loop()</b> routine will call $obj-&gt;mux_timeout($mux, $fh) when the timeout specified in set_timeout is reached where $fh is the same as the one specified in <b>set_timeout()</b> and $obj is its corresponding object (either the unique client specific object or the main listen callback object) and $mux is the main IO::Multiplex object itself.</p> <h2>CALLBACK INTERFACE</h2>
<p>Callback objects should support the following interface. You do not have to provide all of these methods, just provide the ones you are interested in. These are just like the IO::Multiplex hooks except that STDOUT is tied to the corresponding client socket handle for your convenience and to more closely emulate the Net::Server model. However, unlike some other Net::Server personalities, you should never read directly from STDIN yourself. You should define one or more of the following methods:</p> <h3>mux_connection ($mux,$fh)</h3>
<p>(OPTIONAL) Run once when the client first connects if the allow_deny passes. Note that the &quot;$self-&gt;{net_server}-&gt;{server}&quot; property hash may be modified by future connections through Net::Server. Any values within it that this object may need to use later should be copied within its own object at this point.</p>

<pre>  Example:
  $self-&gt;{peerport} = $self-&gt;{net_server}-&gt;{server}-&gt;{peerport};
</pre> <h3>mux_input ($mux,$fh,\$data)</h3>
<p>(REQUIRED) Run each time a packet is read. It should consume $data starting at the left and leave unconsumed data in the scalar for future calls to mux_input.</p> <h3>mux_eof ($mux,$fh,\$data)</h3>
<p>(OPTIONAL) Run once when the client is done writing. It should consume the rest of $data since <b>mux_input()</b> will never be run again.</p> <h3>mux_close ($mux,$fh)</h3>
<p>(OPTIONAL) Run after the entire client socket has been closed. No more attempts should be made to read or write to the client or to STDOUT.</p> <h3>mux_timeout ($mux,$fh)</h3>
<p>(OPTIONAL) Run once when the set_timeout setting expires as explained above.</p> <h2>BUGS</h2>
<p>This is only known to work with TCP servers.</p>
<p>If you need to use the IO::Multiplex style set_timeout / mux_timeout interface, you cannot use the Net::Server style check_for_dequeue / run_dequeue interface. It will not work if the check_for_dequeue option is specified. The run_dequeue method is just a compatibility interface to comply with the Net::Server::Fork style run_dequeue but is implemented in terms of the IO::Multiplex style set_timeout and mux_timeout methods.</p> <h2>AUTHOR</h2>
<p>Rob Brown &lt;bbb@cpan.org&gt;</p> <h2>MAINTAINER</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<pre>  This package may be distributed under the terms of either the
  GNU General Public License
     or the
  Perl Artistic License
  All rights reserved.
</pre> <h2>SEE ALSO</h2>
<p>Net::Server by Paul Seamons &lt;paul@seamons.com&gt;,</p>
<p>IO::Multiplex by Bruce Keeler &lt;bruce@gridpoint.com&gt;.</p>
