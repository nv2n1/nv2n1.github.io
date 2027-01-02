---
title: "Sisimai::Rhost::GSuite(3)"
name: "sisimai-rhost-gsuite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rhost-gsuite/"
description: "Sisimai::Rhost::GSuite – Detect the bounce reason returned from Google Workspace (formerly G Suite)"
---

<p>Sisimai::Rhost::GSuite – Detect the bounce reason returned from Google Workspace (formerly G Suite)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Rhost::GSuite;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Rhost::GSuite&quot; detects the bounce reason from the content of &quot;Sisimai::Fact&quot; object as an argument of find() method when the value of &quot;rhost&quot; of the object end with &quot;googlemail.com&quot; This class is called only &quot;Sisimai::Fact&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>find(Sisimai::Fact Object)</b>&quot;</h3>
<p>find() method detects the bounce reason.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
