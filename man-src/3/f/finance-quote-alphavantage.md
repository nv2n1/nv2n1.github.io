---
title: "Finance::Quote::AlphaVantage(3)"
name: "finance-quote-alphavantage"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-alphavantage/"
description: "Finance::Quote::AlphaVantage – Obtain quotes from https://alphavantage.co"
---

<p>Finance::Quote::AlphaVantage – Obtain quotes from https://alphavantage.co</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new('AlphaVantage', alphavantage =&gt; {API_KEY =&gt; 'your-alphavantage-api-key'});
    %info = $q-&gt;fetch('alphavantage', 'IBM', 'AAPL');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://www.alphavantage.co.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;AlphaVantage&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;alphavantage&quot; fetch method.</p> <h2>API_KEY</h2>
<p>https://www.alphavantage.co requires users to register and obtain an API key, which is also called a token. The token is a sequence of random characters.</p>
<p>The API key may be set by either providing a module specific hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable ALPHAVANTAGE_API_KEY.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::AlphaVantage : symbol, open, close, high, low, last, volume, method, isodate, currency.</p> <h2>CAVEATs</h2>
<p>Since the JSON returned by the GLOBAL_QUOTE API does not specify the currency of the price data, there is no way to determine the correct currency without an additional call to the SYMBOL_SEARCH API. To avoid even slower throttling, this module expects the user to know which securties from certain countries may be traded in the non-ISO4217 currency.</p>
<p>An example are London Stock Exchange traded GBP.L (Global Petroleum Limited) and GBPG.L (Goldman Sachs Access UK Gilts 1-10 Years UCITS ETF CLASS GBP (Dist)). GBP.L is traded in GBX, which is also known as GBp (Great Britain Pence), and GBPG.L is traded in the iso-4217 currency GBP (Great Britain Pounds). The user will need to add &quot;.X&quot; to symbols to return GBX priced securities as GBP. For the example above the user would use the symbol GBP.L.X in the call to the alphavantage method for the prices to be output as GBP.</p>
