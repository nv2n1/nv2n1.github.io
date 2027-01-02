---
title: "Sisimai::RFC3834(3)"
name: "sisimai-rfc3834"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc3834/"
description: "Sisimai::RFC3834 – RFC3834 auto reply message detector"
---

<p>Sisimai::RFC3834 – RFC3834 auto reply message detector</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC3834;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC3834&quot; is a class which called from called from only &quot;Sisimai::Message&quot; when other &quot;Sisimai::Lhost::*&quot; modules did not detected a bounce reason.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() method returns the description string of this module.</p>

<pre>    print Sisimai::RFC3834-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes an auto replied message and return results as an array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
