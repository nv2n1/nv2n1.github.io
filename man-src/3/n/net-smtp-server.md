---
title: "Net::SMTP::Server(3)"
name: "net-smtp-server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtp-server/"
description: "Net::SMTP::Server – A native Perl SMTP Server implementation for Perl."
---

<p>Net::SMTP::Server – A native Perl SMTP Server implementation for Perl.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Carp;
  use Net::SMTP::Server;
  use Net::SMTP::Server::Client;
  use Net::SMTP::Server::Relay;
  $server = new Net::SMTP::Server('localhost', 25) ||
    croak("Unable to handle client connection: $!\n");
  while($conn = $server-&gt;accept()) {
    # We can perform all sorts of checks here for spammers, ACLs,
    # and other useful stuff to check on a connection.
    # Handle the client's connection and spawn off a new parser.
    # This can/should be a fork() or a new thread,
    # but for simplicity...
    my $client = new Net::SMTP::Server::Client($conn) ||
        croak("Unable to handle client connection: $!\n");
    # Process the client.  This command will block until
    # the connecting client completes the SMTP transaction.
    $client-&gt;process || next;
    
    # In this simple server, we're just relaying everything
    # to a server.  If a real server were implemented, you
    # could save email to a file, or perform various other
    # actions on it here.
    my $relay = new Net::SMTP::Server::Relay($client-&gt;{FROM},
                                             $client-&gt;{TO},
                                             $client-&gt;{MSG});
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Net::SMTP::Server module implements an RFC 821 compliant SMTP server, completely in Perl. It's extremely extensible, so adding in things like spam filtering, or more advanced routing and handling features can be easily handled. An additional module, Net::SMTP::Server::Relay has also been implemented as an example of just one application of this extensibility. See the pod for more details on that module. This extension has been tested on both Unix and Win32 platforms.</p>
<p>Creating a new server is as trivial as:</p>

<pre>  $server = new Net::SMTP::Server($host, $port);
</pre>
<p>This creates a new SMTP::Server. Both $host and $port are optional, and default to the current hostname and the standard SMTP port (25). However, if you run on a multi-homed machine, you may want to explicitly specify which interface to bind to.</p>
<p>The server loop should look something like this:</p>

<pre>  while($conn = $server-&gt;accept()) {
    my $client = new Net::SMTP::Server::Client($conn) ||
        croak(&quot;Unable to handle client connection: $!\n&quot;);    
    $client-&gt;process;
  }
</pre>
<p>The server will continue to accept connections forever. Once we have a connection, we create a new Net::SMTP::Server::Client. This is a new client connection that will now be handled. The reason why processing doesn't begin here is to allow for any extensibility or hooks a user may want to add in after we've accepted the client connection, but before we give the initial welcome message to the client. Once we're ready to process an SMTP session, we call $client-&gt;process. This may HANG while the SMTP transaction takes place, as the client and server are communicating back and forth (and if there's a lot of data to transmit, well...).</p>
<p>Once $client-&gt;process returns, various fields have been filled in. Those are:</p>

<pre>  $client-&gt;{TO}    -- This is an array containing the intended
                      recipients for this message.  There may be
                      multiple recipients for any given message.
  $client-&gt;{FROM}  -- This is the sender of the given message.
  $client-&gt;{MSG}   -- The actual message data. :)
</pre>
<p>The SMTP::Server module performs no other processing for the user. It's meant to give you the building blocks of an extensible SMTP server implementation. For example, using the MIME modules, you can easily process $client-&gt;{MSG} to handle MIME attachments, etc. Or you could implement ACLs to control who can connect to the server, or what actions are taken. Finally, a suggested use that the author himself uses, is as an SMTP relay. There are lots of times I need access to an SMTP server just to send a message, but don't have access to one for whatever reason (firewalls, permissions, etc). You can run your own SMTP server whether under Unix or Win32 environments, and simply point your favorite mail client to it when sending messages. See the Net::SMTP::Server::Relay modules for details on that use.</p> <h2>AUTHOR AND COPYRIGHT Net::SMTP::Server / SMTP::Server is Copyright(C) 1999, MacGyver (aka Habeeb J. Dihu) &lt;macgyver@tos.net&gt;. ALL RIGHTS RESERVED.</h2>
<p>You may distribute this package under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Net::SMTP::Server::Client, Net::SMTP::Server::Relay</p>
