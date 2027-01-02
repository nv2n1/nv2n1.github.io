---
title: "Sisimai::Reason::Rejected(3)"
name: "sisimai-reason-rejected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-rejected/"
description: "Sisimai::Reason::Rejected – Bounce reason is \"rejected\" or not."
---

<p>Sisimai::Reason::Rejected – Bounce reason is &quot;rejected&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Rejected;
    print Sisimai::Reason::Rejected-&gt;match('550 Address rejected');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Rejected&quot; checks the bounce reason is &quot;rejected&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the SMTP connection to the destination server was rejected by the sender's email address (envelope from). Sisimai set &quot;rejected&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in the bounce email is 5.1.8 or the SMTP connection has been rejected due to the argument of SMTP &quot;MAIL&quot; command.</p>

<pre>    &lt;kijitora@example.org&gt;:
    Connected to 192.0.2.225 but sender was rejected.
    Remote host said: 550 5.7.1 &lt;root@nijo.example.jp&gt;... Access denied
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;rejected&quot;.</p>

<pre>    print Sisimai::Reason::Rejected-&gt;text;  # rejected
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Rejected-&gt;match('550 Address rejected');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;rejected&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2019,2021-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
