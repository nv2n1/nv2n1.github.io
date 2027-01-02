---
title: "Sisimai::Lhost::Postfix(3)"
name: "sisimai-lhost-postfix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-postfix/"
description: "Sisimai::Lhost::Postfix – bounce mail decoder class for Postfix <https://www.postfix.org/>."
---

<p>Sisimai::Lhost::Postfix – bounce mail decoder class for Postfix &lt;https://www.postfix.org/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::Postfix;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::Postfix&quot; decodes a bounce email which created by Postfix &lt;https://www.postfix.org/&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::Postfix-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
