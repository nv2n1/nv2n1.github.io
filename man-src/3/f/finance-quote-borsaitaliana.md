---
title: "Finance::Quote::BorsaItaliana(3)"
name: "finance-quote-borsaitaliana"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-borsaitaliana/"
description: "Finance::Quote::BorsaItaliana – Obtain bond quotes from Borsa Italiana site"
---

<p>Finance::Quote::BorsaItaliana – Obtain bond quotes from Borsa Italiana site</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch("borsa_italiana","{ISIN_CODE}");</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from Borsa Italiana site</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;BorsaItaliana&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;borsa_italiana&quot; fetch method. Currently this module retrieves data for bonds only.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::BorsaItaliana : name, symbol, price, last, isodate, currency, method, exchange.</p>
