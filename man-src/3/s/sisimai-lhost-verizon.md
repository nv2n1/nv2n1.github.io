---
title: "Sisimai::Lhost::Verizon(3)"
name: "sisimai-lhost-verizon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-verizon/"
description: "Sisimai::Lhost::Verizon – bounce mail decoder class for Verizon <https://www.verizon.com/>."
---

<p>Sisimai::Lhost::Verizon – bounce mail decoder class for Verizon &lt;https://www.verizon.com/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::Verizon;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::Verizon&quot; decodes a bounce email which created by Verizon &lt;https://www.verizon.com/&gt;. Methods in the module are called from only Sisimai::Message.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::Verizon-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
