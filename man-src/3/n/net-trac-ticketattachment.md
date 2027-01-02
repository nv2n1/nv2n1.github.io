---
title: "Net::Trac::TicketAttachment(3)"
name: "net-trac-ticketattachment"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-ticketattachment/"
description: "Net::Trac::TicketAttachment – Represents a single attachment for a Trac ticket"
---

<p>Net::Trac::TicketAttachment – Represents a single attachment for a Trac ticket</p> <h2>DESCRIPTION</h2>
<p>This class represents a single attachment for a Trac ticket. You do not want to deal with instantiating this class yourself. Instead let Net::Trac::Ticket do the work.</p> <h2>ACCESSORS</h2> <h3>connection</h3>
<p>Returns the Net::Trac::Connection used by this class.</p> <h3>ticket</h3>
<p>Returns the ID of the ticket to which this attachment belongs.</p> <h3>filename</h3> <h3>description</h3> <h3>url</h3>
<p>Relative to the remote Trac instance URL as set in the Net::Trac::Connection.</p> <h3>content</h3>
<p>returns the content of the attachment</p> <h3>content_type</h3>
<p>returns the content_type of the attachment</p> <h3>size</h3>
<p>In bytes.</p> <h3>author</h3> <h3>date</h3>
<p>Returns a DateTime object.</p> <h2>PRIVATE METHODS</h2> <h3>_parse_html_chunk STRING</h3>
<p>Parses a specific chunk of HTML (as extracted by Net::Trac::Ticket) into the various fields.</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
