---
title: "Sisimai::Reason::BadReputation(3)"
name: "sisimai-reason-badreputation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-badreputation/"
description: "Sisimai::Reason::BadReputation – Bounce reason is \"badreputation\" or not."
---

<p>Sisimai::Reason::BadReputation – Bounce reason is &quot;badreputation&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::BadReputation;
    print Sisimai::Reason::BadReputation-&gt;match('rate limited due to IP reputation.');  # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::BadReputation&quot; checks the bounce reason is &quot;badreputation&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that an email rejected due to a reputation score of the sender IP address.</p>

<pre>    Action: failed
    Status: 5.7.1
    Remote-MTA: dns; gmail-smtp-in.l.google.com
    Diagnostic-Code: smtp; 550-5.7.1 [192.0.2.22] Our system has detected that this message is
                           likely suspicious due to the very low reputation of the sending IP
                           address. To best protect our users from spam, the message has been
                           blocked. Please visit https://support.google.com/mail/answer/188131
                           for more information.
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;badreputation&quot;.</p>

<pre>    print Sisimai::Reason::BadReputation-&gt;text;  # badreputation
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::BadReputation-&gt;match('low reputation of the sending IP');    # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;badreputation&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2022,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
