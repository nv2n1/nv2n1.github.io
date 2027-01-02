---
title: "Net::SMTP::Server::Client(3)"
name: "net-smtp-server-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtp-server-client/"
description: "Net::SMTP::Server::Client – Client session handling for Net::SMTP::Server."
---

<p>Net::SMTP::Server::Client – Client session handling for Net::SMTP::Server.</p> <h2>SYNOPSIS</h2>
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
<p>The Net::SMTP::Server::Client module implements all the session handling required for a Net::SMTP::Server::Client connection. The above example demonstrates how to use Net::SMTP::Server::Client with Net::SMTP::Server to handle SMTP connections.</p>
<p>$client = new Net::SMTP::Server::Client($conn)</p>
<p>Net::SMTP::Server::Client accepts one argument that must be a handle to a connection that will be used for communication.</p>
<p>Once you have a new client session, simply call:</p>
<p>$client-&gt;process</p>
<p>This processes an SMTP transaction. THIS MAY APPEAR TO HANG -- ESPECIALLY IF THERE IS A LARGE AMOUNT OF DATA BEING SENT. Once this method returns, the server will have processed an entire SMTP transaction, and is ready to continue.</p>
<p>Once $client-&gt;process returns, various fields have been filled in. Those are:</p>

<pre>  $client-&gt;{TO}    -- This is an array containing the intended
                      recipients for this message.  There may be
                      multiple recipients for any given message.
  $client-&gt;{FROM}  -- This is the sender of the given message.
  $client-&gt;{MSG}   -- The actual message data. :)
</pre> <h2>AUTHOR AND COPYRIGHT Net::SMTP::Server / SMTP::Server is Copyright(C) 1999, MacGyver (aka Habeeb J. Dihu) &lt;macgyver@tos.net&gt;. ALL RIGHTS RESERVED.</h2>
<p>You may distribute this package under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Net::SMTP::Server::Server, Net::SMTP::Server::Relay</p>
