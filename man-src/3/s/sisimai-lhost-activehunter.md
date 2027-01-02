---
title: "Sisimai::Lhost::Activehunter(3)"
name: "sisimai-lhost-activehunter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-activehunter/"
description: "Sisimai::Lhost::Activehunter – bounce mail decodeder class for QUALITIA Active!hunter <https://www.qualitia.com/jp/product/ah/function.html>"
---

<p>Sisimai::Lhost::Activehunter – bounce mail decodeder class for QUALITIA Active!hunter &lt;https://www.qualitia.com/jp/product/ah/function.html&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::Activehunter;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::Activehunter&quot; decodes a bounce email which created by QUALITIA Active!hunter &lt;https://www.qualitia.com/jp/product/ah/function.html&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() method returns description string of this module.</p>

<pre>    print Sisimai::Lhost::Activehunter-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
