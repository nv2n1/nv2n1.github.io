---
title: "Sisimai::Reason::HasMoved(3)"
name: "sisimai-reason-hasmoved"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-hasmoved/"
description: "Sisimai::Reason::HasMoved – Bounce reason is \"hasmoved\" or not."
---

<p>Sisimai::Reason::HasMoved – Bounce reason is &quot;hasmoved&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::HasMoved;
    print Sisimai::Reason::HasMoved-&gt;match('address neko@example.jp has been replaced by ...');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::HasMoved&quot; checks the bounce reason is &quot;hasmoved&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the user's mailbox has moved (and is not forwarded automatically). Sisimai will set &quot;hasmoved&quot; to the reason of the email bounce if the value of the &quot;Status:&quot; field in the bounce email is 5.1.6.</p>

<pre>    &lt;kijitora@example.go.jp&gt;: host mx1.example.go.jp[192.0.2.127] said: 550 5.1.6 recipient
        no longer on server: kijitora@example.go.jp (in reply to RCPT TO command)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;hasmoved&quot;.</p>

<pre>    print Sisimai::Reason::HasMoved-&gt;text;  # hasmoved
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::HasMoved-&gt;match('address cat@example.jp has been replaced by ');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;hasmoved&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2016,2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
