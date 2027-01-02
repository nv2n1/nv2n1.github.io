---
title: "Sisimai::RFC3464(3)"
name: "sisimai-rfc3464"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc3464/"
description: "Sisimai::RFC3464 – bounce mail decoder class for a bounce mail which have fields defined in RFC3464"
---

<p>Sisimai::RFC3464 – bounce mail decoder class for a bounce mail which have fields defined in RFC3464</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC3464;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC3464&quot; is a class which called from called from only &quot;Sisimai::Message&quot; when other &quot;Sisimai::Lhost::*&quot; modules did not detected a bounce reason.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() method returns the description string of this module.</p>

<pre>    print Sisimai::RFC3464-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method method decodes a bounced email and return results as an array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
