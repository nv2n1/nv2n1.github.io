---
title: "Sisimai::Reason::MailboxFull(3)"
name: "sisimai-reason-mailboxfull"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-mailboxfull/"
description: "Sisimai::Reason::MailboxFull – Bounce reason is \"mailboxfull\" or not."
---

<p>Sisimai::Reason::MailboxFull – Bounce reason is &quot;mailboxfull&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::MailboxFull;
    print Sisimai::Reason::MailboxFull-&gt;match('400 4.2.3 Mailbox full');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::MailboxFull&quot; checks the bounce reason is &quot;mailboxfull&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the recipient's mailbox is full. Sisimai will set &quot;mailboxfull&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in a bounce email is 4.2.2 or 5.2.2.</p>

<pre>    Action: failed
    Status: 5.2.2
    Diagnostic-Code: smtp;550 5.2.2 &lt;kijitora@example.jp&gt;... Mailbox Full
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;mailboxfull&quot;.</p>

<pre>    print Sisimai::Reason::MailboxFull-&gt;text;  # mailboxfull
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::MailboxFull-&gt;match('400 4.2.3 Mailbox full');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;mailboxfull&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
