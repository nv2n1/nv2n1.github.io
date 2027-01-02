---
title: "RT::Action::SMSNotify(3)"
name: "rt-action-smsnotify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-action-smsnotify/"
description: "RT::Action::SMSNotify – an action to send SMS notifications"
---

<p>RT::Action::SMSNotify – an action to send SMS notifications</p> <h2>DESCRIPTION</h2>
<p>See RT::Extension::SMSNotify for details on how to use this extension, including how to customise error reporting.</p>
<p>This action may be invoked directly, from rt-crontool, or via a Scrip.</p> <h2>ARGUMENTS</h2>
<p>&quot;RT::Action::SMSNotify&quot; takes a single argument, like all other RT actions. The argument is a comma-delimited string of codes indicating where the module should get phone numbers to SMS from. Wherever a group appears in a category, all the users from that group will be recursively added.</p>
<p>Recognised codes are:</p> <h3>TicketRequestors</h3>
<p>The ticket requestor(s). May be groups.</p> <h3>TicketCc</h3>
<p>All entries in the ticket Cc field</p> <h3>TicketAdminCc</h3>
<p>All entries in the ticket AdminCc field</p> <h3>TicketOwner</h3>
<p>The ticket Owner field</p> <h3>QueueCc</h3>
<p>All queue watchers in the Cc category on the queue</p> <h3>QueueAdminCc</h3>
<p>All queue watchers in the AdminCc category on the queue</p> <h3>g:name</h3>
<p>The RT group with name 'name'. Ignored with a warning if it doesn't exist. No mechanism for escaping commas in names is provided.</p> <h3>p:number</h3>
<p>A phone number, specified in +0000000 form with no spaces, commas etc.</p> <h3>filtermodule:</h3>
<p>You may override the phone number filter function on a per-call basis by passing filtermodule: in the arguments. The argument must be the name of a module that defines a GetPhoneForUser function.</p>
<p>This can appear anywhere in the argument string. For example, to force the use of the OnShift filter for this action, you might write:</p>

<pre> TicketAdminCc,TicketRequestors,TicketOwner,TicketCc,filtermodule:RT::Extension::SMSNotify::OnShift
</pre>
