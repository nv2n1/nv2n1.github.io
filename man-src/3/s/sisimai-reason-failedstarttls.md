---
title: "Sisimai::Reason::FailedSTARTTLS(3)"
name: "sisimai-reason-failedstarttls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-failedstarttls/"
description: "Sisimai::Reason::FailedSTARTTLS – Bounce reason is \"FailedSTARTTLS\" or not."
---

<p>Sisimai::Reason::FailedSTARTTLS – Bounce reason is &quot;FailedSTARTTLS&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::FailedSTARTTLS;
    print Sisimai::Reason::FailedSTARTTLS-&gt;match('5.7.10 STARTTLS is required to send mail');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::FailedSTARTTLS&quot; checks the bounce reason is &quot;FailedSTARTTLS&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class. This is the error related to STARTTLS, DANE, MTA-STS, and so on.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;failedstarttls&quot;.</p>

<pre>    print Sisimai::Reason::FailedSTARTTLS-&gt;text;  # failedstarttls
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::FailedSTARTTLS-&gt;match('5.7.10 STARTTLS is required to send mail');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;FailedSTARTTLS&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
