---
title: "Sisimai::Rhost::KDDI(3)"
name: "sisimai-rhost-kddi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rhost-kddi/"
description: "Sisimai::Rhost::KDDI – Detect the bounce reason returned from au (KDDI)."
---

<p>Sisimai::Rhost::KDDI – Detect the bounce reason returned from au (KDDI).</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Rhost::KDDI;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Rhost::KDDI&quot; detects the bounce reason from the content of &quot;Sisimai::Fact&quot; object as an argument of find() method when the value of &quot;rhost&quot; of the object is &quot;msmx.au.com&quot; or &quot;lsean.ezweb.ne.jp&quot;. This class is called only &quot;Sisimai::Fact&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>find(Sisimai::Fact Object)</b>&quot;</h3>
<p>find() method detects the bounce reason.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018,2020,2021,2023-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
