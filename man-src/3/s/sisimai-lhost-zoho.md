---
title: "Sisimai::Lhost::Zoho(3)"
name: "sisimai-lhost-zoho"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-zoho/"
description: "Sisimai::Lhost::Zoho – bounce mail decoder class for Zoho Mail <https://www.zoho.com/mail/>."
---

<p>Sisimai::Lhost::Zoho – bounce mail decoder class for Zoho Mail &lt;https://www.zoho.com/mail/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::Zoho;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::Zoho&quot; decodes a bounce email which created by Zoho Mail &lt;https://www.zoho.com/mail/&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::Zoho-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
