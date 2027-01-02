---
title: "RT::Client::REST::Ticket(3)"
name: "rt-client-rest-ticket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-ticket/"
description: "RT::Client::REST::Ticket – ticket object representation."
---

<p>RT::Client::REST::Ticket – ticket object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rt = RT::Client::REST-&gt;new(server =&gt; $ENV{RTSERVER});
  # Create a new ticket:
  my $ticket = RT::Client::REST::Ticket-&gt;new(
    rt =&gt; $rt,
    queue =&gt; "General",
    subject =&gt; $subject,
  )-&gt;store(text =&gt; "This is the initial text of the ticket");
  print "Created a new ticket, ID ", $ticket-&gt;id, "\n";
  # Update
  my $ticket = RT::Client::REST::Ticket-&gt;new(
    rt  =&gt; $rt,
    id  =&gt; $id,
    priority =&gt; 10,
  )-&gt;store;
  # Retrieve
  my $ticket =&gt; RT::Client::REST::Ticket-&gt;new(
    rt =&gt; $rt,
    id =&gt; $id,
  )-&gt;retrieve;
  unless ($ticket-&gt;owner eq $me) {
    $ticket-&gt;steal;     # Give me more work!
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>RT::Client::REST::Ticket</b> is based on RT::Client::REST::Object. The representation allows one to retrieve, edit, comment on, and create tickets in RT.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>This is the numeric ID of the ticket.</dd> 
<dt><b>queue</b></dt> 
<dd>This is the <b>name</b> of the queue (not numeric id).</dd> 
<dt><b>owner</b></dt> 
<dd>Username of the owner.</dd> 
<dt><b>creator</b></dt> 
<dd>Username of RT user who created the ticket.</dd> 
<dt><b>subject</b></dt> 
<dd>Subject of the ticket.</dd> 
<dt><b>status</b></dt> 
<dd>The status is usually one of the following: &quot;new&quot;, &quot;open&quot;, &quot;resolved&quot;, &quot;stalled&quot;, &quot;rejected&quot;, and &quot;deleted&quot;. However, custom RT installations sometimes add their own statuses.</dd> 
<dt><b>priority</b></dt> 
<dd>Ticket priority. Usually a numeric value.</dd> 
<dt><b>initial_priority</b></dt> 
 
<dt><b>final_priority</b></dt> 
 
<dt><b>requestor</b></dt> 
<dd>This is the attribute for setting the requestor on ticket creation. If you use requestors to do this in 3.8, the recipient may not receive an auto-reply from RT because the ticket is initially created as the user your REST session is connected as. <p>It is a list attribute (for explanation of list attributes, see <b>LIST ATTRIBUTE PROPERTIES</b> in RT::Client::REST::Object).</p> </dd> 
<dt><b>requestors</b></dt> 
<dd>This contains e-mail addresses of the requestors. <p>It is a list attribute (for explanation of list attributes, see <b>LIST ATTRIBUTE PROPERTIES</b> in RT::Client::REST::Object).</p> </dd> 
<dt><b>cc</b></dt> 
<dd>A list of e-mail addresses used to notify people of 'correspond' actions.</dd> 
<dt><b>admin_cc</b></dt> 
<dd>A list of e-mail addresses used to notify people of all actions performed on a ticket.</dd> 
<dt><b>created</b></dt> 
<dd>Time at which ticket was created. Note that this is an immutable field and therefore the value cannot be changed..</dd> 
<dt><b>starts</b></dt> 
 
<dt><b>started</b></dt> 
 
<dt><b>due</b></dt> 
 
<dt><b>resolved</b></dt> 
 
<dt><b>told</b></dt> 
 
<dt><b>time_estimated</b></dt> 
 
<dt><b>time_worked</b></dt> 
 
<dt><b>time_left</b></dt> 
 
<dt><b>last_updated</b></dt> 

</dl> <h3>Attributes storing a time</h3>
<p>The attributes which store a time stamp have an additional accessor with the suffix &quot;_datetime&quot; (e.g. &quot;resolved_datetime&quot;). This allows you can get and set the stored value as a DateTime object. Internally, it is converted into the date-time string which RT uses, which is assumed to be in UTC.</p> <h2>DB METHODS</h2>
<p>For full explanation of these, please see <b>&quot;DB METHODS&quot;</b> in RT::Client::REST::Object documentation.</p>
<dl> 
<dt><b>retrieve</b></dt> 
<dd>Retrieve RT ticket from database.</dd> 
<dt><b>store ([text =&gt; </b><b>$text</b><b>])</b></dt> 
<dd>Create or update the ticket. When creating a new ticket, optional 'text' parameter can be supplied to set the initial text of the ticket.</dd> 
<dt><b>search</b></dt> 
<dd>Search for tickets that meet specific conditions.</dd>
</dl> <h2>TICKET-SPECIFIC METHODS</h2>
<dl> 
<dt><b>comment</b> (message =&gt; $message, %opts)</dt> 
<dd>Comment on this ticket with message $message. %opts is a list of key-value pairs as follows:</dd>
</dl> <dl> 
<dt><b>attachments</b></dt> 
<dd>List of filenames (an array reference) that should be attached to the ticket along with the comment.</dd> 
<dt><b>cc</b></dt> 
<dd>List of e-mail addresses to send carbon copies to (an array reference).</dd> 
<dt><b>bcc</b></dt> 
<dd>List of e-mail addresses to send blind carbon copies to (an array reference).</dd>
</dl> 
<dl> 
<dt><b>correspond</b> (message =&gt; $message, %opts)</dt> 
<dd>Add correspondence to the ticket. Takes exactly the same arguments as the <b>comment</b> method above.</dd> 
<dt><b>attachments</b></dt> 
<dd>Get attachments associated with this ticket. What is returned is an object of type RT::Client::REST::SearchResult which can then be used to get at objects of type RT::Client::REST::Attachment.</dd> 
<dt><b>transactions</b></dt> 
<dd>Get transactions associated with this ticket. Optionally, you can specify exactly what types of transactions you want listed, for example:  <pre>  my $result = $ticket-&gt;transactions(type =&gt; [qw(Comment Correspond)]);
    </pre> <p>Please reference RT::Client::REST documentation for the full list of valid transaction types.</p> <p>Return value is an object of type RT::Client::REST::SearchResult which can then be used to iterate over transaction objects (RT::Client::REST::Transaction).</p> </dd> 
<dt><b>take</b></dt> 
<dd>Take this ticket. If you already the owner of this ticket, &quot;RT::Client::REST::Object::NoopOperationException&quot; will be thrown.</dd> 
<dt><b>untake</b></dt> 
<dd>Untake this ticket. If Nobody is already the owner of this ticket, &quot;RT::Client::REST::Object::NoopOperationException&quot; will be thrown.</dd> 
<dt><b>steal</b></dt> 
<dd>Steal this ticket. If you already the owner of this ticket, &quot;RT::Client::REST::Object::NoopOperationException&quot; will be thrown.</dd>
</dl> <h2>CUSTOM FIELDS</h2>
<p>This class inherits 'cf' method from RT::Client::REST::Object. To create a ticket with a bunch of custom fields, use the following approach:</p>

<pre>  RT::Client::REST::Ticket-&gt;new(
    rt =&gt; $rt,
    # blah blah
    cf =&gt; {
      'field one' =&gt; $value1,
      'field two' =&gt; $another_value,
    },
  )-&gt;store;
</pre>
<p>Some more examples:</p>

<pre>  # Update a custom field value:
  $ticket-&gt;cf('field one' =&gt; $value1);
  $ticket-&gt;store;
  # Get a custom field value:
  my $another value = $ticket-&gt;cf('field two');
  # Get a list of ticket's custom field names:
  my @custom_fields = $ticket-&gt;cf;
</pre> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'ticket'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST, RT::Client::REST::Object, RT::Client::REST::Attachment, RT::Client::REST::SearchResult, RT::Client::REST::Transaction.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
