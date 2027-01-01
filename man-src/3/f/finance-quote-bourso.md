---
title: "Finance::Quote::Bourso(3)"
name: "finance-quote-bourso"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-bourso/"
description: "Finance::Quote::Bourso – Obtain quotes from Boursorama."
---

<p>Finance::Quote::Bourso – Obtain quotes from Boursorama.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch("bourso","ml");  # Only query Bourso</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the &quot;Paris Stock Exchange&quot;, https://www.boursorama.com. All stocks are available.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;bourso&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information obtained by this module may be covered by www.boursorama.com terms and conditions See https://www.boursorama.com/ for details.</p> <h2>LABELS RETURNED</h2>
<p>The following labels will be returned by Finance::Quote::Bourso : name, last, symbol, date, isodate, method, currency. For some symbols, additional information is available: exchange, high, low, close, net, volume.</p> <h2>SEE ALSO</h2>
<p>Boursorama (french web site), https://www.boursorama.com</p>
