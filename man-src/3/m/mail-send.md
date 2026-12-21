---
title: "Mail::Send(3)"
name: "mail-send"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-send/"
description: "Mail::Send – Simple electronic mail interface"
---

<p>Mail::Send – Simple electronic mail interface</p> <h2>SYNOPSIS</h2>
<pre><code>  require Mail::Send;
  $msg = Mail::Send-&gt;new;
  $msg = Mail::Send-&gt;new(Subject =&gt; 'example', To =&gt; 'timbo');
  $msg-&gt;to('user@host');
  $msg-&gt;to('user@host', 'user2@example.com');
  $msg-&gt;subject('example subject');
  $msg-&gt;cc('user@host');
  $msg-&gt;bcc('someone@else');
  $msg-&gt;set($header, @values);
  $msg-&gt;add($header, @values);
  $msg-&gt;delete($header);
  # Launch mailer and set headers. The filehandle returned
  # by open() is an instance of the Mail::Mailer class.
  # Arguments to the open() method are passed to the Mail::Mailer
  # constructor.
  $fh = $msg-&gt;open;   # some default mailer
  $fh = $msg-&gt;open('sendmail'); # explicit
  print $fh "Body of message";
  $fh-&gt;close          # complete the message and send it
      or die "couldn't send whole message: $!\n";</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Send creates e-mail messages without using the Mail::Header knowledge, which means that all escaping and folding must be done by you! Also: do not forget to escape leading dots. Simplicity has its price.</p>
<p>When you have time, take a look at Mail::Transport which is part of the MailBox suite.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Mail::Send-&gt;<b>new</b>(PAIRS)</dt> 
<dd>A list of header fields (provided as key-value PAIRS) can be used to initialize the object, limited to the few provided as method: &quot;to&quot;, &quot;subject&quot;, &quot;cc&quot;, and &quot;bcc&quot;. For other header fields, use <b>add()</b>.</dd>
</dl> <h3>Header fields</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>($fieldname, @values)</dt> 
<dd>Add values to the list of defined values for the $fieldname.</dd> 
<dt>$obj-&gt;<b>bcc</b>(@values)</dt> 
 
<dt>$obj-&gt;<b>cc</b>(@values)</dt> 
 
<dt>$obj-&gt;<b>delete</b>($fieldname)</dt> 
 
<dt>$obj-&gt;<b>set</b>($fieldname, @values)</dt> 
<dd>The @values will replace the old values for the $fieldname. Returned is the LIST of values after modification.</dd> 
<dt>$obj-&gt;<b>subject</b>(@values)</dt> 
 
<dt>$obj-&gt;<b>to</b>(@values)</dt> 

</dl> <h3>Sending</h3>
<dl> 
<dt>$obj-&gt;<b>open</b>(%options)</dt> 
<dd>The %options are used to initiate a mailer object via <b>Mail::Mailer::new()</b>. Then <b>Mail::Mailer::open()</b> is called with the knowledge collected in this &quot;Mail::Send&quot; object. <p>Be warned: this module implements raw smtp, which means that you have to escape lines which start with a dot, by adding one in front.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
