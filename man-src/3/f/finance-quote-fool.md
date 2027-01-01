---
title: "Finance::Quote::Fool(3)"
name: "finance-quote-fool"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-fool/"
description: "Finance::Quote::Fool – Obtain quotes from the Motley Fool web site."
---

<p>Finance::Quote::Fool – Obtain quotes from the Motley Fool web site.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch('fool','GE', 'INTC');</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from the Motley Fool website (http://caps.fool.com). The site provides date from NASDAQ, NYSE and AMEX.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;Fool&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information returned by this module is governed by the Motley Fool's terms and conditions.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::Fool: symbol, open, high, low, volume, last, currency, method.</p> <h2>SEE ALSO</h2>
<p>Motley Fool, http://www.fool.com</p>
<p>Finance::Quote.</p>
