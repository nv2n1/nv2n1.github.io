---
title: "Sisimai::Reason::Expired(3)"
name: "sisimai-reason-expired"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-expired/"
description: "Sisimai::Reason::Expired – Bounce reason is \"expired\" or not."
---

<p>Sisimai::Reason::Expired – Bounce reason is &quot;expired&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Expired;
    print Sisimai::Reason::Expired-&gt;match('400 Delivery time expired');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Expired&quot; checks the bounce reason is &quot;expired&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the delivery time has expired due to a connection failure or a network error and the message you sent has been in the queue for long time.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;expired&quot;.</p>

<pre>    print Sisimai::Reason::Expired-&gt;text;  # expired
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Expired-&gt;match('400 Delivery time expired');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;expired&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
