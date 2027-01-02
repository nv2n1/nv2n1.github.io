---
title: "Sisimai::Reason::HostUnknown(3)"
name: "sisimai-reason-hostunknown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-hostunknown/"
description: "Sisimai::Reason::HostUnknown – Bounce reason is \"hostunknown\" or not."
---

<p>Sisimai::Reason::HostUnknown – Bounce reason is &quot;hostunknown&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::HostUnknown;
    print Sisimai::Reason::HostUnknown-&gt;match('550 5.2.1 Host Unknown');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::HostUnknown&quot; checks the bounce reason is &quot;hostunknown&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the domain part (Right hand side of &quot;@&quot; sign) of the recipient's email address does not exist. In many case, the domain part is misspelled, or the domain name has been expired. Sisimai will set &quot;hostunknown&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in a bounce mail is 5.1.2.</p>

<pre>    Your message to the following recipients cannot be delivered:
    &lt;kijitora@example.cat&gt;:
    &lt;&lt;&lt; No such domain.
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;hostunknown&quot;.</p>

<pre>    print Sisimai::Reason::HostUnknown-&gt;text;  # hostunknown
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::HostUnknown-&gt;match('550 5.2.1 Host Unknown');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;hostunknown&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2018,2020,2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
