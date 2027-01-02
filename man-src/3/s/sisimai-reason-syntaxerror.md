---
title: "Sisimai::Reason::SyntaxError(3)"
name: "sisimai-reason-syntaxerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-syntaxerror/"
description: "Sisimai::Reason::SyntaxError – Bounce reason is \"syntaxerror\" or not."
---

<p>Sisimai::Reason::SyntaxError – Bounce reason is &quot;syntaxerror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::SyntaxError;
    print Sisimai::Reason::SyntaxError-&gt;text;   # syntaxerror</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::SyntaxError&quot; checks the bounce reason is &quot;syntaxerror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the destination mail server could not recognize the SMTP command which is sent from the sender's MTA. Sisimai will set &quot;syntaxerror&quot; to the reason if the value of &quot;replycode&quot; begins with 50 such as 502, or 503.</p>

<pre>    Action: failed
    Status: 5.5.0
    Diagnostic-Code: SMTP; 503 Improper sequence of commands
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;syntaxerror&quot;.</p>

<pre>    print Sisimai::Reason::SyntaxError-&gt;text;  # syntaxerror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method always return 0</p> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;syntaxerror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2016,2018,2020,2021,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
