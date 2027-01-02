---
title: "Net::Trac::Ticket(3)"
name: "net-trac-ticket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-ticket/"
description: "Net::Trac::Ticket – Create, read, and update tickets on a remote Trac instance"
---

<p>Net::Trac::Ticket – Create, read, and update tickets on a remote Trac instance</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ticket = Net::Trac::Ticket-&gt;new( connection =&gt; $trac );
    $ticket-&gt;load( 1 );
    
    print $ticket-&gt;summary, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a ticket on a remote Trac instance. It provides methods for creating, reading, and updating tickets and their history as well as adding comments and getting attachments.</p> <h3>timestamp_to_datetime $stamp</h3>
<p>Accept's a timestamp in Trac's somewhat idiosyncratic format and returns a DateTime object</p> <h2>METHODS</h2> <h3>new HASH</h3>
<p>Takes a key &quot;connection&quot; with a value of a Net::Trac::Connection. Returns an empty ticket object.</p> <h3>load ID</h3>
<p>Loads up the ticket with the specified ID. Returns the ticket ID loaded on success and undef on failure.</p> <h3>load_from_hashref HASHREF [SKIP]</h3>
<p>You should never need to use this method yourself. Loads a ticket from a hashref of data, optionally skipping metadata loading (values of &quot;valid_*&quot; accessors).</p> <h3>create HASH</h3>
<p>Creates and loads a new ticket with the values specified. Returns undef on failure and the new ticket ID on success.</p> <h3>update HASH</h3>
<p>Updates the current ticket with the specified values.</p>
<p>Returns undef on failure, and the ID of the current ticket on success.</p> <h3>comment TEXT</h3>
<p>Adds a comment to the current ticket. Returns undef on failure, true on success.</p> <h3>history</h3>
<p>Returns a Net::Trac::TicketHistory object for this ticket.</p> <h3>comments</h3>
<p>Returns an array or arrayref (depending on context) of history entries which have comments included. This will include history entries representing attachments if they have descriptions.</p> <h3>attach PARAMHASH</h3>
<p>Attaches the specified &quot;file&quot; with an optional &quot;description&quot;. Returns undef on failure and the new Net::Trac::TicketAttachment object on success.</p> <h3>attachments</h3>
<p>Returns an array or arrayref (depending on context) of all the Net::Trac::TicketAttachment objects for this ticket.</p> <h2>ACCESSORS</h2> <h3>connection</h3> <h3>id</h3> <h3>summary</h3> <h3>type</h3> <h3>status</h3> <h3>priority</h3> <h3>severity</h3> <h3>resolution</h3> <h3>owner</h3> <h3>reporter</h3> <h3>cc</h3> <h3>description</h3> <h3>keywords</h3> <h3>component</h3> <h3>milestone</h3> <h3>version</h3> <h3>created</h3>
<p>Returns a DateTime object</p> <h3>last_modified</h3>
<p>Returns a DateTime object</p> <h3>basic_statuses</h3>
<p>Returns a list of the basic statuses available for a ticket. Others may be defined by the remote Trac instance, but we have no way of easily getting them.</p> <h3>valid_props</h3>
<p>Returns a list of the valid properties of a ticket.</p> <h3>add_custom_props</h3>
<p>Adds custom properties to valid properties list.</p> <h3>valid_create_props</h3>
<p>Returns a list of the valid properties specifiable when creating a ticket.</p> <h3>valid_update_props</h3>
<p>Returns a list of the valid updatable properties.</p> <h3>Valid property values</h3>
<p>These accessors are loaded from the remote Trac instance with the valid values for the properties upon instantiation of a ticket object.</p>
<dl> 
<dt>valid_milestones</dt> 
 
<dt>valid_types</dt> 
 
<dt>valid_components</dt> 
 
<dt>valid_priorities</dt> 
 
<dt>valid_resolutions - Only loaded when a ticket is loaded.</dt> 
 
<dt>valid_severities - May not be provided by the Trac instance.</dt> 

</dl> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
