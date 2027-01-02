---
title: "Sisimai::Rhost::Mimecast(3)"
name: "sisimai-rhost-mimecast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rhost-mimecast/"
description: "Sisimai::Rhost::Mimecast – Detect the bounce reason returned from Mimecast"
---

<p>Sisimai::Rhost::Mimecast – Detect the bounce reason returned from Mimecast</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Rhost::Mimecast;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Rhost::Mimecast&quot; detects the bounce reason from the content of &quot;Sisimai::Fact&quot; object as an argument of find() method when the value of &quot;rhost&quot; or &quot;destination&quot; of the object is &quot;mimecast.com&quot;. This class is called only &quot;Sisimai::Fact&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>find(Sisimai::Fact Object)</b>&quot;</h3>
<p>find() method detects the bounce reason.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2022-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
