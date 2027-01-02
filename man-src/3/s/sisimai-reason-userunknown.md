---
title: "Sisimai::Reason::UserUnknown(3)"
name: "sisimai-reason-userunknown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-userunknown/"
description: "Sisimai::Reason::UserUnknown – Bounce reason is \"userunknown\" or not."
---

<p>Sisimai::Reason::UserUnknown – Bounce reason is &quot;userunknown&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::UserUnknown;
    print Sisimai::Reason::UserUnknown-&gt;match('550 5.1.1 Unknown User');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::UserUnknown&quot; checks the bounce reason is &quot;userunknown&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the local part (left hand side of &quot;@&quot; sign) of the recipient's email address does not exist. In many case, the user has changed the internet service provider, or has quit company, or the local part is misspelled. Sisimai will set &quot;userunknown&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in the bounce email is 5.1.1, or the connection was refused at SMTP &quot;RCPT&quot; command, or the contents of &quot;Diagnostic-Code:&quot; field represents that it is unknown user.</p>

<pre>    &lt;kijitora@example.co.jp&gt;: host mx01.example.co.jp[192.0.2.8] said:
      550 5.1.1 Address rejected kijitora@example.co.jp (in reply to
      RCPT TO command)
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;userunknown&quot;.</p>

<pre>    print Sisimai::Reason::UserUnknown-&gt;text;  # userunknown
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::UserUnknown-&gt;match('550 5.1.1 Unknown User');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;userunknown&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
