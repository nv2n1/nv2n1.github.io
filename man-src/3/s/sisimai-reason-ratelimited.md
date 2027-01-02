---
title: "Sisimai::Reason::RateLimited(3)"
name: "sisimai-reason-ratelimited"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-ratelimited/"
description: "Sisimai::Reason::RateLimited – Bounced due to that too many connections."
---

<p>Sisimai::Reason::RateLimited – Bounced due to that too many connections.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::RateLimited;
    print Sisimai::Reason::RateLimited-&gt;match('Connection rate limit exceeded');    # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::RateLimited&quot; checks the bounce reason is &quot;ratelimited&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the SMTP connection was rejected temporarily due to too fast or too many concurrency connections to the remote server. This reason has added in Sisimai 4.1.26.</p>

<pre>    &lt;kijitora@example.ne.jp&gt;: host mx02.example.ne.jp[192.0.1.20] said:
        452 4.3.2 Connection rate limit exceeded. (in reply to MAIL FROM command)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;ratelimited&quot;.</p>

<pre>    print Sisimai::Reason::RateLimited-&gt;text;  # ratelimited
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::RateLimited-&gt;match('Connection rate limit exceeded');  # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;ratelimited&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
