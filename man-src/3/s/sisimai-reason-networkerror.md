---
title: "Sisimai::Reason::NetworkError(3)"
name: "sisimai-reason-networkerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-networkerror/"
description: "Sisimai::Reason::NetworkError – Bounce reason is \"networkerror\" or not."
---

<p>Sisimai::Reason::NetworkError – Bounce reason is &quot;networkerror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::NetworkError;
    print Sisimai::Reason::NetworkError-&gt;match('554 5.4.6 Too many hops'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::NetworkError&quot; checks the bounce reason is &quot;networkerror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the SMTP connection failed due to DNS look up failure or other network problems. This reason has added in Sisimai 4.1.12.</p>

<pre>    A message is delayed for more than 10 minutes for the following
    list of recipients:
    kijitora@neko.example.jp: Network error on destination MXs
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;networkerror&quot;.</p>

<pre>    print Sisimai::Reason::NetworkError-&gt;text;  # networkerror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::NetworkError-&gt;match('5.3.5 System config error'); # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;networkerror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020-2022,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
