---
title: "Net::Trac::TicketHistory(3)"
name: "net-trac-tickethistory"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-tickethistory/"
description: "Net::Trac::TicketHistory – A Trac ticket's history"
---

<p>Net::Trac::TicketHistory – A Trac ticket's history</p> <h2>SYNOPSIS</h2>
<pre><code>    my $history = Net::Trac::TicketHistory-&gt;new( connection =&gt; $trac );
    $history-&gt;load( 13 );
    # Print the authors of all the changes to ticket #13
    for ( @{ $history-&gt;entries } ) {
        print $_-&gt;author, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a Trac ticket's history and is really just a collection of Net::Trac::TicketHistoryEntries.</p> <h2>ACCESSORS</h2> <h3>connection</h3> <h3>ticket</h3>
<p>Returns the ID of the ticket whose history this object represents.</p> <h3>entries</h3>
<p>Returns an arrayref of Net::Trac::TicketHistoryEntrys.</p> <h2>METHODS</h2> <h3>load ID</h3>
<p>Loads the history of the specified ticket.</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
