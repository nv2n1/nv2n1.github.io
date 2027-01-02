---
title: "Sisimai::Reason::MailerError(3)"
name: "sisimai-reason-mailererror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-mailererror/"
description: "Sisimai::Reason::MailerError – Bounce reason is \"mailererror\" or not."
---

<p>Sisimai::Reason::MailerError – Bounce reason is &quot;mailererror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::MailerError;
    print Sisimai::Reason::MailerError-&gt;match('X-Unix; 255');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::MailerError&quot; checks the bounce reason is &quot;mailererror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the mailer program has not exited successfully or exited unexpectedly on the destination mail server.</p>

<pre>    X-Actual-Recipient: X-Unix; |/home/kijitora/mail/catch.php
    Diagnostic-Code: X-Unix; 255
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;mailererror&quot;.</p>

<pre>    print Sisimai::Reason::MailerError-&gt;text;  # mailererror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::MailerError-&gt;match('X-Unix; 255');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;mailererror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2017,2020,2021,2023-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
