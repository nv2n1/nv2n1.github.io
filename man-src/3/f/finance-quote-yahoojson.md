---
title: "Finance::Quote::YahooJSON(3)"
name: "finance-quote-yahoojson"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-yahoojson/"
description: "Finance::Quote::YahooJSON – Obtain quotes from Yahoo Finance through JSON call"
---

<p>Finance::Quote::YahooJSON – Obtain quotes from Yahoo Finance through JSON call</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch('yahoo_json','SBIN.NS');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from Yahoo as JSON</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;YahooJSON&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;yahoo_json&quot; fetch method.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::YahooJSON : name, last, isodate, volume, currency, method, exchange, type, div_yield eps pe year_range open high low close.</p>
