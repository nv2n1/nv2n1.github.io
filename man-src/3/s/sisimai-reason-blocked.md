---
title: "Sisimai::Reason::Blocked(3)"
name: "sisimai-reason-blocked"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-blocked/"
description: "Sisimai::Reason::Blocked – Bounce reason is \"blocked\" or not."
---

<p>Sisimai::Reason::Blocked – Bounce reason is &quot;blocked&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Blocked;
    print Sisimai::Reason::Blocked-&gt;match('Access from ip address 192.0.2.1 blocked'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Blocked&quot; checks the bounce reason is &quot;blocked&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that SMTP connection was rejected due to a client IP address or a hostname, or the parameter of &quot;HELO&quot; or &quot;EHLO&quot; command. This reason has added in Sisimai 4.0.0.</p>

<pre>    &lt;kijitora@example.net&gt;:
    Connected to 192.0.2.112 but my name was rejected.
    Remote host said: 501 5.0.0 Invalid domain name
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;blocked&quot;.</p>

<pre>    print Sisimai::Reason::Blocked-&gt;text;  # blocked
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Blocked-&gt;match('Access from ip address 192.0.2.1 blocked');  # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;blocked&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
