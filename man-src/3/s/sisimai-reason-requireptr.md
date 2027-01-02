---
title: "Sisimai::Reason::RequirePTR(3)"
name: "sisimai-reason-requireptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-requireptr/"
description: "Sisimai::Reason::RequirePTR – Bounce reason is \"requireptr\" or not."
---

<p>Sisimai::Reason::RequirePTR – Bounce reason is &quot;requireptr&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::RequirePTR;
    print Sisimai::Reason::-&gt;match('The IP address sending this message does not have a PTR recor'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::RequirePTR&quot; checks the bounce reason is &quot;requireptr&quot; or not. This class is called only from &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the SMTP connection was rejected due to missing PTR record or having invalid PTR record at the source IP address used for the SMTP connection.</p>

<pre>    host gmail-smtp-in.l.google.com[142.251.170.27] said:
    [192.0.2.25] The IP address sending this message does not have a PTR record setup, or the
    corresponding forward DNS entry does not point to the sending IP. As a policy, Gmail does
    not accept messages from IPs with missing PTR records. For more information, go to
    https://support.google.com/mail/answer/81126#ip-practices (in reply to end of DATA command)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;requireptr&quot;.</p>

<pre>    print Sisimai::Reason::RequirePTR-&gt;text;  # &quot;requireptr&quot;
</pre>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::RequirePTR-&gt;match('Reverse DNS failed');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;requireptr&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
