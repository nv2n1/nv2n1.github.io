---
title: "Sisimai::Reason::Filtered(3)"
name: "sisimai-reason-filtered"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-filtered/"
description: "Sisimai::Reason::Filtered – Bounce reason is \"filtered\" or not."
---

<p>Sisimai::Reason::Filtered – Bounce reason is &quot;filtered&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Filtered;
    print Sisimai::Reason::Filtered-&gt;match('550 5.1.2 User reject');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Filtered&quot; checks the bounce reason is &quot;filtered&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that an email has been rejected by a header content after SMTP &quot;DATA&quot; command. In Japanese cellular phones, the error will incur that the sender's email address or the domain is rejected by recipient's email configuration. Sisimai will set &quot;filtered&quot; to the reason of email bounce if the value of &quot;Status:&quot; field in the bounce email is 5.2.0 or 5.2.1.</p>
<p>This error reason is almost the same as &quot;UserUnknown&quot;.</p>

<pre>    ... while talking to mfsmax.ntt.example.ne.jp.:
    &gt;&gt;&gt; DATA
    &lt;&lt;&lt; 550 Unknown user kijitora@ntt.example.ne.jp
    554 5.0.0 Service unavailable
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;filtered&quot;.</p>

<pre>    print Sisimai::Reason::Filtered-&gt;text;  # filtered
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Filtered-&gt;match('550 5.1.2 User reject');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;filtered&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from Sisimai::Reason class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
