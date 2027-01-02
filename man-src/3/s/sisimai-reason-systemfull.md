---
title: "Sisimai::Reason::SystemFull(3)"
name: "sisimai-reason-systemfull"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-systemfull/"
description: "Sisimai::Reason::SystemFull – Bounce reason is \"systemfull\" or not."
---

<p>Sisimai::Reason::SystemFull – Bounce reason is &quot;systemfull&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::SystemFull;
    print Sisimai::Reason::SystemFull-&gt;match('Mail System Full');   # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::SystemFull&quot; checks the bounce reason is &quot;systemfull&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the destination mail server's storage (or spool) is full. Sisimai will set &quot;systemfull&quot; to the reason of email bounce if the value of &quot;Status:&quot; field in a bounce email is 4.3.1 or 5.3.1.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;systemfull&quot;.</p>

<pre>    print Sisimai::Reason::SystemFull-&gt;text;  # systemfull
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::SystemFull-&gt;match('Mail System Full');   # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;systemfull&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
