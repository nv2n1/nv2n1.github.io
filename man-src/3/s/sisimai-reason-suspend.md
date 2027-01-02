---
title: "Sisimai::Reason::Suspend(3)"
name: "sisimai-reason-suspend"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-suspend/"
description: "Sisimai::Reason::Suspend – Bounce reason is \"suspend\" or not."
---

<p>Sisimai::Reason::Suspend – Bounce reason is &quot;suspend&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Suspend;
    print Sisimai::Reason::Suspend-&gt;match('recipient suspend the service'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Suspend&quot; checks the bounce reason is &quot;suspend&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class. This is the error that the recipient account is being suspended due to unpaid, or being inactive, or other reasons.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;suspend&quot;.</p>

<pre>    print Sisimai::Reason::Suspend-&gt;text;  # suspend
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Suspend-&gt;match('recipient suspend the service'); # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;suspend&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
