---
title: "Sisimai::Rhost::FrancePTT(3)"
name: "sisimai-rhost-franceptt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rhost-franceptt/"
description: "Sisimai::Rhost::FrancePTT – Detect the bounce reason returned from Orange and La Poste."
---

<p>Sisimai::Rhost::FrancePTT – Detect the bounce reason returned from Orange and La Poste.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Rhost::FrancePTT;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Rhost::FrancePTT&quot; detects the bounce reason from the content of &quot;Sisimai::Fact&quot; object as an argument of find() method when the value of &quot;rhost&quot; of the object end with &quot;laposte.net&quot; or &quot;orange.fr&quot;. This class is called only &quot;Sisimai::Fact&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>find(Sisimai::Fact Object)</b>&quot;</h3>
<p>find() method detects the bounce reason.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2017-2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
