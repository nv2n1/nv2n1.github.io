---
title: "Net::SMTP::Server::Relay(3)"
name: "net-smtp-server-relay"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtp-server-relay/"
description: "Net::SMTP::Server::Relay – A simple relay module for Net::SMTP::Server."
---

<p>Net::SMTP::Server::Relay – A simple relay module for Net::SMTP::Server.</p> <h2>SYNOPSIS</h2>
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
<p>The Net::SMTP::Server::Relay module implements simple SMTP relaying for use with the Net::SMTP::Server module. All this module does is to take a given message and iterate through the list of recipients, doing DNS lookups for the associated MX record and delivering the messages. This module makes extensive use of the plethora of other modules already implemented for Perl (specifically the DNS and Net::SMTP modules in this case), and should give but a glimpse of the potential for extending the Net::SMTP::Server's functionality to provide a full-featured SMTP server, native to Perl.</p>
<p>The above example illustrates the use of the Net::SMTP::Server::Relay modules -- you simply have to instantiate the module, passing along the sender, recipients, and message. More formally:</p>

<pre>  $relay = new Net::SMTP::Server::Relay($from, @to, $msg);
</pre>
<p>Where $from is the sender, @to is an array containing the list of recipients, and $msg is the message to relay.</p> <h2>AUTHOR AND COPYRIGHT Net::SMTP::Server / SMTP::Server is Copyright(C) 1999, MacGyver (aka Habeeb J. Dihu) &lt;macgyver@tos.net&gt;. ALL RIGHTS RESERVED.</h2>
<p>You may distribute this package under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Net::SMTP::Server::Server, Net::SMTP::Server::Client</p>
