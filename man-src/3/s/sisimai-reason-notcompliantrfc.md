---
title: "Sisimai::Reason::NotCompliantRFC(3)"
name: "sisimai-reason-notcompliantrfc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-notcompliantrfc/"
description: "Sisimai::Reason::NotCompliantRFC – Bounce reason is \"notcompliantrfc\" or not."
---

<p>Sisimai::Reason::NotCompliantRFC – Bounce reason is &quot;notcompliantrfc&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::NotCompliantRFC;
    print Sisimai::Reason::NotCompliantRFC-&gt;match('This message is not RFC 5322 compliant.');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::NotCompliantRFC&quot; checks the bounce reason is &quot;notcompliantrfc&quot; or not. This class is called only from &quot;Sisimai::Reason class&quot;.</p>
<p>This is the error that the email is not compliant RFC 5322 or other email related RFCs. For example, there are multiple &quot;Subject&quot; headers in the email.</p>

<pre>    host aspmx.l.google.com[142.251.170.26] said: This message is not RFC 5322 compliant. There are
    multiple Subject headers. To reduce the amount of spam sent to Gmail, this message has been
    blocked. Please visit https://support.google.com/mail/?p=RfcMessageNonCompliant and review RFC
    5322 specifications for more information. - gsmtp (in reply to end of DATA command)&quot;,
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;notcompliantrfc&quot;.</p>

<pre>    print Sisimai::Reason::NotCompliantRFC-&gt;text;  # notcompliantrfc
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::NotCompliantRFC-&gt;match('This message is not RFC 5322 compliant');    # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;notcompliantrfc&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
