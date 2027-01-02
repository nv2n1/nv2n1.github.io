---
title: "Sisimai::Reason::EmailTooLarge(3)"
name: "sisimai-reason-emailtoolarge"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-emailtoolarge/"
description: "Sisimai::Reason::EmailTooLarge – Bounce reason is \"emailtoolarge\" or not."
---

<p>Sisimai::Reason::EmailTooLarge – Bounce reason is &quot;emailtoolarge&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::EmailTooLarge;
    print Sisimai::Reason::EmailTooLarge-&gt;match('400 Message too big');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::EmailTooLarge&quot; checks the bounce reason is &quot;emailtoolarge&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the sent email size is too big for the destination mail server. In many case, There are many attachment files with the email, or the file size is too large. Sisimai will set &quot;emailtoolarge&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in the bounce email is 5.2.3 or 5.3.4.</p>

<pre>    Action: failed
    Status: 553 Exceeded maximum inbound message size
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;emailtoolarge&quot;.</p>

<pre>    print Sisimai::Reason::EmailTooLarge-&gt;text;  # emailtoolarge
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::EmailTooLarge-&gt;match('400 Message too big');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;emailtoolarge&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
