---
title: "Sisimai::Order(3)"
name: "sisimai-order"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-order/"
description: "Sisimai::Order – A Class for making an optimized order list for calling MTA modules in \"Sisimai::Lhost::*\""
---

<p>Sisimai::Order – A Class for making an optimized order list for calling MTA modules in &quot;Sisimai::Lhost::*&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Order</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Order&quot; class makes optimized order list which include MTA modules to be loaded on first from MTA specific headers in the bounce mail headers such as &quot;X-Failed-Recipients:&quot;, which MTA modules for JSON structure.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>another()</b>&quot;</h3>
<p>another() method returns another list of MTA modules as an array reference. Another list is defined at this class.</p>

<pre>    print for Sisimai::Order-&gt;another-&gt;@*;
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015-2017,2019-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
