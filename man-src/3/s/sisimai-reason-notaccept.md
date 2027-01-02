---
title: "Sisimai::Reason::NotAccept(3)"
name: "sisimai-reason-notaccept"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-notaccept/"
description: "Sisimai::Reason::NotAccept – Bounce reason is \"notaccept\" or not."
---

<p>Sisimai::Reason::NotAccept – Bounce reason is &quot;notaccept&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::NotAccept;
    print Sisimai::Reason::NotAccept-&gt;match('domain does not exist:');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::NotAccept&quot; checks the bounce reason is &quot;notaccept&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the destination mail server does (or can) not accept any email. In many case, the server is high load or under the maintenance. Sisimai will set &quot;notaccept&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in the bounce email is 5.3.2 or the value of SMTP reply code is 556.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;notaccept&quot;.</p>

<pre>    print Sisimai::Reason::NotAccept-&gt;text;  # notaccept
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::NotAccept-&gt;match('domain does not exist:');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;notaccept&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
