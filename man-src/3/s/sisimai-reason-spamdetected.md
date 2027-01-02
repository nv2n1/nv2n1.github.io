---
title: "Sisimai::Reason::SpamDetected(3)"
name: "sisimai-reason-spamdetected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-spamdetected/"
description: "Sisimai::Reason::SpamDetected – Bounce reason is \"spamdetected\" due to Spam content in the message or not."
---

<p>Sisimai::Reason::SpamDetected – Bounce reason is &quot;spamdetected&quot; due to Spam content in the message or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::SpamDetected;
    print Sisimai::Reason::SpamDetected-&gt;match('550 spam detected');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::SpamDetected&quot; checks the bounce reason is &quot;spamdetected&quot; due to the spam content in the message or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the message you sent was rejected by the spam filter which is running on the remote host. This reason has added in Sisimai 4.1.25.</p>

<pre>    Action: failed
    Status: 5.7.1
    Diagnostic-Code: smtp; 550 5.7.1 Message content rejected, UBE, id=00000-00-000
    Last-Attempt-Date: Thu, 9 Apr 2008 23:34:45 +0900 (JST)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;spamdetected&quot;.</p>

<pre>    print Sisimai::Reason::SpamDetected-&gt;text;  # spamdetected
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::SpamDetected-&gt;match('550 Spam detected');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;rejected&quot; due to the spam content in the message. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2018,2020-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
