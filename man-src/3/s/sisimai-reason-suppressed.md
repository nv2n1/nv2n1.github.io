---
title: "Sisimai::Reason::Suppressed(3)"
name: "sisimai-reason-suppressed"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-suppressed/"
description: "Sisimai::Reason::Suppressed – Bounce reason is \"suppressed\" or not."
---

<p>Sisimai::Reason::Suppressed – Bounce reason is &quot;suppressed&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::Suppressed;
    print Sisimai::Reason::Suppressed-&gt;match('address neko@example.jp in the suppression list'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::Suppressed&quot; checks the bounce reason is &quot;suppressed&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class.</p>
<p>This is the error that the recipient adddress is listed in the suppression list of the relay server, and was not delivered.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;suppressed&quot;.</p>

<pre>    print Sisimai::Reason::Suppressed-&gt;text;  # suppressed
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::Suppressed-&gt;match('address cat@example.jp is in the suppression list'); # 1
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;suppressed&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
