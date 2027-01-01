---
title: "Finance::Quote::Deka(3)"
name: "finance-quote-deka"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-deka/"
description: "Finance::Quote::Deka – Obtain quotes from DEKA (Wertpapierhaus der Sparkassen)."
---

<p>Finance::Quote::Deka	- Obtain quotes from DEKA (Wertpapierhaus der Sparkassen).</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch("deka","DE0008474503");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about DEKA managed funds.</p>
<p>Information returned by this module is governed by DEKA's terms and conditions.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::DEKA: exchange, name, date, price, last.</p> <h2>SEE ALSO</h2>
<p>DEKA (Deka Investments), http://www.deka.de/</p>
