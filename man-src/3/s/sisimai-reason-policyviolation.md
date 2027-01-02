---
title: "Sisimai::Reason::PolicyViolation(3)"
name: "sisimai-reason-policyviolation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-policyviolation/"
description: "Sisimai::Reason::PolicyViolation – Bounce reason is \"policyviolation\" or not."
---

<p>Sisimai::Reason::PolicyViolation – Bounce reason is &quot;policyviolation&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::PolicyViolation;
    print Sisimai::Reason::PolicyViolation-&gt;match('5.7.9 Header error');    # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::PolicyViolation&quot; checks the bounce reason is &quot;policyviolation&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that a policy violation was detected on the destination mail host. When the header content or the format of the original message violates their security policies, or multiple addresses exist in the &quot;From:&quot; header, Sisimai will set &quot;policyviolation&quot;.</p>

<pre>    Action: failed
    Status: 5.7.0
    Remote-MTA: DNS; gmail-smtp-in.l.google.com
    Diagnostic-Code: SMTP; 552-5.7.0 Our system detected an illegal attachment on your message. Please
    Last-Attempt-Date: Tue, 28 Apr 2009 11:02:45 +0900 (JST)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;policyviolation&quot;.</p>

<pre>    print Sisimai::Reason::PolicyViolation-&gt;text;  # policyviolation
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::PolicyViolation-&gt;match('5.7.9 Header error');    # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;policyviolation&quot;. The argument must be &lt;CSisimai::Fact&gt; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2017-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
