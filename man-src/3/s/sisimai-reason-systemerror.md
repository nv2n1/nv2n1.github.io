---
title: "Sisimai::Reason::SystemError(3)"
name: "sisimai-reason-systemerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-systemerror/"
description: "Sisimai::Reason::SystemError – Bounce reason is \"systemerror\" or not."
---

<p>Sisimai::Reason::SystemError – Bounce reason is &quot;systemerror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::SystemError;
    print Sisimai::Reason::SystemError-&gt;match('5.3.5 System config error'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::SystemError&quot; checks the bounce reason is &quot;systemerror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class. This is the error that the email has bounced due to system error on the remote host such as LDAP connection failures or other internal system errors.</p>

<pre>    &lt;kijitora@example.net&gt;:
    Unable to contact LDAP server. (#4.4.3)I'm not going to try again; this
    message has been in the queue too long.
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;systemerror&quot;.</p>

<pre>    print Sisimai::Reason::SystemError-&gt;text;  # systemerror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::SystemError-&gt;match('5.3.5 System config error'); # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;systemerror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2022,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
