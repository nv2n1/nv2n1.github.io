---
title: "Sisimai::Reason::Feedback(3)"
name: "sisimai-reason-feedback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-feedback/"
description: "Sisimai::Reason::Feedback – Email forwarded as a complaint message"
---

<p>Sisimai::Reason::Feedback – Email forwarded as a complaint message</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Feedback;
    print Sisimai::Reason::Feedback-&gt;text; # feedback</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Feedback&quot; is for only returning the text and the description. This class is called only from &quot;Sisimai-&quot;<b>reason()</b>&gt; method and &quot;Sisimai::ARF&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;feedback&quot;.</p>

<pre>    print Sisimai::Reason::Feedback-&gt;text;  # feedback
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method always return 0</p> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method always return 0</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
