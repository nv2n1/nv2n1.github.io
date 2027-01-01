---
title: "Finance::Quote::Finanzpartner(3)"
name: "finance-quote-finanzpartner"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-finanzpartner/"
description: "Finance::Quote::Finanzpartner – Obtain quotes from Finanzpartner.de."
---

<p>Finance::Quote::Finanzpartner – Obtain quotes from Finanzpartner.de.</p> <h2>SYNOPSIS</h2>
<pre><code>use Finance::Quote;
$q = Finance::Quote-&gt;new("Finanzpartner");
%info = $q-&gt;fetch("finanzpartner","LU0055732977");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains quotes from Finanzpartner.de (http://www.finanzpartner.de) by WKN or ISIN.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::Finanzpartner: name, date, price, last, method.</p> <h2>SEE ALSO</h2>
<p>Finanzpartner, http://www.finanzpartner.de/</p>
<p>Finance::Quote;</p>
