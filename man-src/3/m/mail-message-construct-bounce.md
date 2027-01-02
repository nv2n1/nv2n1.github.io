---
title: "Mail::Message::Construct::Bounce(3)"
name: "mail-message-construct-bounce"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-bounce/"
description: "Mail::Message::Construct::Bounce – bounce a Mail::Message"
---

<p>Mail::Message::Construct::Bounce – bounce a Mail::Message</p> <h2>SYNOPSIS</h2>
<pre><code>  $message-&gt;bounce(To =&gt; 'you')-&gt;send;</code></pre><h2>DESCRIPTION</h2>
<p>Complex functionality on Mail::Message objects is implemented in different files which are autoloaded. This file implements the functionality related to bouncing messages off to other destinations.</p>
<p><b>Be warned:</b> bouncing messages was very common practice in the past, but does not play well together with SPF spam protection. Unless you bounce messages which originate from inside your own infrastructure, you may get the message rejected by the spam-filters of the receivers. The way around it, is to implement ARC... which the MailBox suite did not try (yet).</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$obj-&gt;<b>bounce</b>( [&lt;$rg_object|%options&gt;] )</dt> 
<dd>The program calling this method considers itself as an intermediate step in the message delivery process; it therefore leaves a resent group of header fields as trace. <p>When a message is received, the Mail Transfer Agent (MTA) adds a &quot;Received&quot; field to the header. As %options, you may specify lines which are added to the resent group of that received field. &quot;Resent-*&quot; is prepended before the field-names automatically, unless already present.</p> <p>You may also specify an instantiated Mail::Message::Head::ResentGroup (RG) object. See <b>Mail::Message::Head::ResentGroup::new()</b> for the available options. This is required if you want to add a new resent group: create a new &quot;Received&quot; line in the header as well.</p> <p>If you are planning to change the body of a bounce message, don't! Bounced messages have the same message-id as the original message, and therefore should have the same content (message-ids are universally unique). If you still insist, use <b>Mail::Message::body()</b>.</p> <p>» example:</p>  <pre>  my $bounce = $folder-&gt;message(3)-&gt;bounce(To =&gt; 'you', Bcc =&gt; 'everyone');
  $bounce-&gt;send;
  $outbox-&gt;addMessage($bounce);
  my $rg     = Mail::Message::Head::ResentGroup-&gt;new(To =&gt; 'you',
     Received =&gt; 'from ... by ...');
  $msg-&gt;bounce($rg)-&gt;send;
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: method bounce requires To, Cc, or Bcc.</dt> 
<dd>The message <b>bounce()</b> method forwards a received message off to someone else without modification; you must specified it's new destination. If you have the urge not to specify any destination, you probably are looking for <b>reply()</b>. When you wish to modify the content, use <b>forward()</b>. Cast by bounce()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
