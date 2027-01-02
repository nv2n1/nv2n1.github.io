---
title: "RT::Client::REST::Attachment(3)"
name: "rt-client-rest-attachment"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-attachment/"
description: "RT::Client::REST::Attachment – attachment object representation."
---

<p>RT::Client::REST::Attachment – attachment object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $attachments = $ticket-&gt;attachments;
  my $count = $attachments-&gt;count;
  print "There are $count attachments.\n";
  my $iterator = $attachments-&gt;get_iterator;
  while (my $att = &amp;$iterator) {
      print "Id: ", $att-&gt;id, "; Subject: ", $att-&gt;subject, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>An attachment is a second-class citizen, as it does not exist (at least from the current REST protocol implementation) by itself. At the moment, it is always associated with a ticket (see <b>parent_id</b> attribute). Thus, you will rarely retrieve an attachment by itself; instead, you should use attachments() method of RT::Client::REST::Ticket object to get an iterator for all attachments for that ticket.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>Numeric ID of the attachment.</dd> 
<dt><b>creator_id</b></dt> 
<dd>Numeric ID of the user who created the attachment.</dd> 
<dt><b>parent_id</b></dt> 
<dd>Numeric ID of the object the attachment is associated with. This is not a proper attribute of the attachment as specified by REST -- it is simply to store the ID of the RT::Client::REST::Ticket object this attachment belongs to.</dd> 
<dt><b>subject</b></dt> 
<dd>Subject of the attachment.</dd> 
<dt><b>content_type</b></dt> 
<dd>Content type.</dd> 
<dt><b>file_name</b></dt> 
<dd>File name (if any).</dd> 
<dt><b>transaction_id</b></dt> 
<dd>Numeric ID of the RT::Client::REST::Transaction object this attachment is associated with.</dd> 
<dt><b>message_id</b></dt> 
<dd>Message ID.</dd> 
<dt><b>created</b></dt> 
<dd>Time when the attachment was created</dd> 
<dt><b>content</b></dt> 
<dd>Actual content of the attachment.</dd> 
<dt><b>headers</b></dt> 
<dd>Headers (not parsed), if any.</dd> 
<dt><b>parent</b></dt> 
<dd>Parent (not sure what this is yet).</dd> 
<dt><b>content_encoding</b></dt> 
<dd>Content encoding, if any.</dd>
</dl> <h2>METHODS</h2>
<p><b>RT::Client::REST::Attachment</b> is a read-only object, so you cannot store() it. Also, because it is a second-class citizen, you cannot search() or count() it -- use attachments() method provided by RT::Client::REST::Ticket.</p>
<dl> 
<dt>retrieve</dt> 
<dd>To retrieve an attachment, attributes <b>id</b> and <b>parent_id</b> must be set.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>can</b></dt> 
<dd>Wraps the normal <b><i>can()</i></b><i></i> call, to exclude unsupported methods from parent.</dd> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'attachment'.</dd>
</dl> <h2>CREATING ATTACHMENTS</h2>
<p>Currently RT does not allow creating attachments via their API.</p>
<p>See &lt;https://rt-wiki.bestpractical.com/wiki/REST#Ticket_Attachment&gt;</p> <h2>SEE ALSO</h2>
<p>RT::Client::REST::Ticket, RT::Client::REST::SearchResult.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
