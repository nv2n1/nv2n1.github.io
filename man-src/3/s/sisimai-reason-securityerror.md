---
title: "Sisimai::Reason::SecurityError(3)"
name: "sisimai-reason-securityerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-securityerror/"
description: "Sisimai::Reason::SecurityError – Bounce reason is \"securityerror\" or not."
---

<p>Sisimai::Reason::SecurityError – Bounce reason is &quot;securityerror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::SecurityError;
    print Sisimai::Reason::SecurityError-&gt;match('570 5.7.0 Authentication failure');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::SecurityError&quot; checks the bounce reason is &quot;securityerror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the security violation was detected on the destination mail server. Depends on the security policy on the server, the sender's email address is camouflaged address. Sisimai will set &quot;securityerror&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in the bounce email is &quot;5.7.*&quot;.</p>

<pre>    Action: failed
    Status: 5.7.1
    Remote-MTA: DNS; gmail-smtp-in.l.google.com
    Diagnostic-Code: SMTP; 550-5.7.1 [2001:f22:222:1513:192:0:2:2...
    Last-Attempt-Date: Sun, 29 Nov 2015 14:12:25 +0900
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;securityerror&quot;.</p>

<pre>    print Sisimai::Reason::SecurityError-&gt;text;  # securityerror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::SecurityError-&gt;match('570 5.7.0 Authentication failure');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;securityerror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020,2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
