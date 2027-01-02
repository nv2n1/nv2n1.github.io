---
title: "Sisimai::Reason::AuthFailure(3)"
name: "sisimai-reason-authfailure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-authfailure/"
description: "Sisimai::Reason::AuthFailure – Bounce reason is \"authfailure\" or not."
---

<p>Sisimai::Reason::AuthFailure – Bounce reason is &quot;authfailure&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::AuthFailure;
    print Sisimai::Reason::AuthFailure-&gt;match('5.7.9 Header error');    # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::AuthFailure&quot; checks the bounce reason is &quot;authfailure&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that an authenticaion failure related to SPF, DKIM, or DMARC was detected on a destination mail host.</p>

<pre>    Action: failed
    Status: 5.7.1
    Remote-MTA: dns; smtp.example.com
    Diagnostic-Code: smtp; 550 5.7.1 Email rejected per DMARC policy for example.org
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;authfailure&quot;.</p>

<pre>    print Sisimai::Reason::AuthFailure-&gt;text;  # authfailure
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::AuthFailure-&gt;match('5.7.0 SPF Check: fail');    # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;authfailure&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2022-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
