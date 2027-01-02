---
title: "Sisimai::Lhost::Exchange2003(3)"
name: "sisimai-lhost-exchange2003"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-exchange2003/"
description: "Sisimai::Lhost::Exchange2003 – bounce mail decoder class for Microsft Exchange Server 2003 <https://www.microsoft.com/microsoft-365/exchange/email>."
---

<p>Sisimai::Lhost::Exchange2003 – bounce mail decoder class for Microsft Exchange Server 2003 &lt;https://www.microsoft.com/microsoft-365/exchange/email&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::Exchange2003;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::Exchange&quot; decodes a bounce email which created by Microsoft Exchange Server 2003 &lt;https://www.microsoft.com/microsoft-365/exchange/email&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::Exchange2003-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
