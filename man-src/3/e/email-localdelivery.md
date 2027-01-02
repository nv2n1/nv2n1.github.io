---
title: "Email::LocalDelivery(3)"
name: "email-localdelivery"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-localdelivery/"
description: "Email::LocalDelivery – Deliver a piece of email - simply"
---

<p>Email::LocalDelivery – Deliver a piece of email - simply</p> <h2>VERSION</h2>
<p>version 1.201</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::LocalDelivery;
  my @delivered_to = Email::LocalDelivery-&gt;deliver($mail, @boxes);</code></pre><h2>DESCRIPTION</h2>
<p>This module delivers an email to a list of mailboxes.</p>
<p><b>Achtung!</b> You might be better off looking at Email::Sender, and at Email::Sender::Transport::Maildir and Email::Sender::Transport::Mbox. They are heavily used and more carefully monitored.</p> <h2>PERL VERSION</h2>
<p>This code is effectively abandonware. Although releases will sometimes be made to update contact info or to fix packaging flaws, bug reports will mostly be ignored. Feature requests are even more likely to be ignored. (If someone takes up maintenance of this code, they will presumably remove this notice.) This means that whatever version of perl is currently required is unlikely to change -- but also that it might change at any new maintainer's whim.</p> <h2>METHODS</h2> <h3>deliver</h3>
<p>This takes an email, as a plain string, and a list of mailboxes to deliver that mail to. It returns the list of boxes actually written to. If no boxes are given, it assumes the standard Unix mailbox. (Either $ENV{MAIL}, <i>/var/spool/mail/you</i>, <i>/var/mail/you</i>, or <i>~you/Maildir/</i>)</p> <h2>AUTHORS</h2>
<ul> <li>Simon Cozens</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>William Yardley &lt;pep@veggiechinese.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Simon Cozens.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
