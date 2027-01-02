---
title: "Sisimai::Reason::Undefined(3)"
name: "sisimai-reason-undefined"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-undefined/"
description: "Sisimai::Reason::Undefined – Sisimai could not detect the error reason."
---

<p>Sisimai::Reason::Undefined – Sisimai could not detect the error reason.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Undefined;
    print Sisimai::Reason::Undefined-&gt;text; # undefined</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Undefined&quot; is for only returning the text and the description. This class is called only from &quot;Sisimai-&quot;<b>reason()</b>&gt; method.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;undefined&quot;.</p>

<pre>    print Sisimai::Reason::Undefined-&gt;text;  # undefined
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method always return 0</p> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method always return 0</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016,2020,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
