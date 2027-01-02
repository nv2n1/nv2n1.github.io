---
title: "Sisimai::Reason::Delivered(3)"
name: "sisimai-reason-delivered"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-delivered/"
description: "Sisimai::Reason::Delivered – Email delivered successfully"
---

<p>Sisimai::Reason::Delivered – Email delivered successfully</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Delivered;
    print Sisimai::Reason::Delivered-&gt;text; # delivered</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Delivered&quot; checks the email you sent is delivered successfully or not by matching diagnostic messages with message patterns. Sisimai will set &quot;delivered&quot; to the value of &quot;reason&quot; when &quot;Status:&quot; field in the bounce message begins with 2 like following:</p>

<pre>    Final-Recipient: rfc822; kijitora@neko.nyaan.jp
    Action: delivered
    Status: 2.1.5
    Diagnostic-Code: SMTP; 250 2.1.5 OK
</pre>
<p>This class is called only &quot;Sisimai-&quot;<b>reason()</b>&gt; method. This is <b>NOT AN ERROR</b> reason.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() returns the fixed string &quot;delivered&quot;.</p>

<pre>    print Sisimai::Reason::Delivered-&gt;text;  # delivered
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method always return 0</p> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method always return 0</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016,2020,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
