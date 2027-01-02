---
title: "Sisimai::Lhost::DeutscheTelekom(3)"
name: "sisimai-lhost-deutschetelekom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-deutschetelekom/"
description: "Sisimai::Lhost::DeutscheTelekom – bounce mail decoder class for Deutsche Telekom <https://www.telekom.com/>."
---

<p>Sisimai::Lhost::DeutscheTelekom – bounce mail decoder class for Deutsche Telekom &lt;https://www.telekom.com/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::DeutscheTelekom;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::DeutscheTelekom&quot; decodes a bounce email which created by Deutsche Telekom &lt;https://www.telekom.com/&gt; or T-Online &lt;https://www.t-online.de/&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::DeutscheTelekom-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
