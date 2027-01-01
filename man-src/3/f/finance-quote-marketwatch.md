---
title: "Finance::Quote::MarketWatch(3)"
name: "finance-quote-marketwatch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-marketwatch/"
description: "Finance::Quote::MarketWatch – Obtain quotes from MarketWatch Website"
---

<p>Finance::Quote::MarketWatch – Obtain quotes from MarketWatch Website</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("marketwatch", "aapl");  # Only query marketwatch
    %info = $q-&gt;fetch("nyse", "f");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://www.marketwatch.com/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;marketwatch&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;marketwatch&quot;, &quot;nyse&quot;, and &quot;nasdaq&quot; fetch methods.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>last</dt> 
 
<dt>date</dt> 
 
<dt>currency</dt> 

</dl>
