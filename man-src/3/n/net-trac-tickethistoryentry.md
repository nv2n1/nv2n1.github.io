---
title: "Net::Trac::TicketHistoryEntry(3)"
name: "net-trac-tickethistoryentry"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-tickethistoryentry/"
description: "Net::Trac::TicketHistoryEntry – A single history entry for a Trac ticket"
---

<p>Net::Trac::TicketHistoryEntry – A single history entry for a Trac ticket</p> <h2>DESCRIPTION</h2>
<p>This class represents a single item in a Trac ticket history.</p> <h2>ACCESSORS</h2> <h3>connection</h3>
<p>Returns a Net::Trac::Connection.</p> <h3>author</h3> <h3>date</h3>
<p>Returns a DateTime object.</p> <h3>category</h3> <h3>content</h3> <h3>prop_changes</h3>
<p>Returns a hashref (property names as the keys) of Net::Trac::TicketPropChanges associated with this history entry.</p> <h3>attachment</h3>
<p>if there's attachment, return it, else, return undef</p> <h3>ticket</h3>
<p>A weak reference to the ticket object for this ticket history entry</p> <h3>is_create</h3>
<p>A boolean. Returns true if this is the transaction which created the ticket</p> <h2>METHODS</h2> <h3>parse_feed_entry</h3>
<p>Takes a feed entry from a ticket history feed and parses it to fill out the fields of this class.</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
