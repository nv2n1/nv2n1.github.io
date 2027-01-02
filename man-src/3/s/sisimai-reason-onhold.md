---
title: "Sisimai::Reason::OnHold(3)"
name: "sisimai-reason-onhold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason-onhold/"
description: "Sisimai::Reason::OnHold – Bounce reason is \"onhold\" or not."
---

<p>Sisimai::Reason::OnHold – Bounce reason is &quot;onhold&quot; or not.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason::OnHold;
    print Sisimai::Reason::OnHold-&gt;match; # 0</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason::OnHold&quot; checks the bounce reason is &quot;onhold&quot; or not. This class is called only &quot;Sisimai::Reason&quot; class. Sisimai will set &quot;onhold&quot; to the reason of email bounce if there is no (or less) detailed information about email bounce for judging the reason.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>text()</b>&quot;</h3>
<p>text() method returns the fixed string &quot;onhold&quot;.</p>

<pre>    print Sisimai::Reason::OnHold-&gt;text;  # onhold
</pre> <h3>&quot;<b>match(string)</b>&quot;</h3>
<p>match() method returns 1 if the argument matched with patterns defined in this class.</p>

<pre>    print Sisimai::Reason::OnHold-&gt;match; # 0;
</pre> <h3>&quot;<b>true(Sisimai::Fact)</b>&quot;</h3>
<p>true() method returns 1 if the bounce reason is &quot;onhold&quot;. The argument must be &quot;Sisimai::Fact&quot; object and this method is called only from &quot;Sisimai::Reason&quot; class.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2020,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
