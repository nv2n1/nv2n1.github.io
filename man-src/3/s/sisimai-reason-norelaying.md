---
title: "Sisimai::Reason::NoRelaying(3)"
name: "sisimai-reason-norelaying"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-norelaying/"
description: "Sisimai::Reason::NoRelaying – Bounce reason is \"norelaying\" or not."
---

<p>Sisimai::Reason::NoRelaying – Bounce reason is &quot;norelaying&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::NoRelaying;
    print Sisimai::Reason::NoRelaying-&gt;match('Relaying denied');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::NoRelaying&quot; checks the bounce reason is &quot;norelaying&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class. This is the error that the SMTP connection rejected with an error message like &quot;Relaying Denied&quot;.</p>

<pre>    ... while talking to mailin-01.mx.example.com.:
    &gt;&gt;&gt; RCPT To:&lt;kijitora@example.org&gt;
    &lt;&lt;&lt; 554 5.7.1 &lt;kijitora@example.org&gt;: Relay access denied
    554 5.0.0 Service unavailable
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;norelaying&quot;.</p>

<pre>    print Sisimai::Reason::NoRelaying-&gt;text;  # norelaying
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::NoRelaying-&gt;match('Relaying denied');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;norelaying&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
