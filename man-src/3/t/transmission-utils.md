---
title: "Transmission::Utils(3)"
name: "transmission-utils"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-utils/"
description: "Transmission::Utils – Utilies for modules that use Transmission::*"
---

<p>Transmission::Utils – Utilies for modules that use Transmission::*</p> <h2>FUNCTIONS</h2> <h3>from_numeric_status</h3>
<pre> $str = from_numeric_status($int);
</pre>
<p>Will translate a numeric status description from Transmission to something readable.</p> <h3>to_numeric_status</h3>
<pre> $int = to_numeric_status($str);
</pre>
<p>Will translate a status description to a number used by Transmission.</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client</p>
