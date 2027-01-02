---
title: "Sisimai::Reason::ContentError(3)"
name: "sisimai-reason-contenterror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-contenterror/"
description: "Sisimai::Reason::ContentError – Bounce reason is \"contenterror\" or not."
---

<p>Sisimai::Reason::ContentError – Bounce reason is &quot;contenterror&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::ContentError;
    print Sisimai::Reason::ContentError-&gt;match('550 Message Filterd'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::ContentError&quot; checks the bounce reason is &quot;contenterror&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the destination mail server has rejected email due to the header format of the email like the following. Sisimai will set &quot;contenterror&quot; to the reason of the email bounce if the value of &quot;Status:&quot; field in a bounce email is &quot;5.6.*&quot;.</p>
<dl> 
<dt>- 8 bit data in message header</dt> 
 
<dt>- Too many &quot;Received:&quot; headers</dt> 
 
<dt>- Invalid MIME headers</dt> 

</dl>

<pre>    ... while talking to g5.example.net.:
    &gt;&gt;&gt; DATA
    &lt;&lt;&lt; 550 5.6.9 improper use of 8-bit data in message header
    554 5.0.0 Service unavailable
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;contenterror&quot;.</p>

<pre>    print Sisimai::Reason::ContentError-&gt;text;  # contenterror
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::ContentError-&gt;match('550 Message Filterd'); # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;contenterror&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2021,2022,2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
