---
title: "Finance::Quote::StockData(3)"
name: "finance-quote-stockdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-stockdata/"
description: "Finance::Quote::StockData – Obtain quotes from StockData.org"
---

<p>Finance::Quote::StockData – Obtain quotes from StockData.org</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new('StockData',
        stockdata =&gt; {API_KEY =&gt; 'your-stockdata-api-token'});
    %info = $q-&gt;fetch('stockdata', 'AAPL');  # Only query foobar
    %info = $q-&gt;fetch('nyse', 'IBM');     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://www.stockdata.org/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;stockdata&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;stockdata&quot;, &quot;nyse&quot;, &quot;nasdaq&quot; fetch methods. Currently stock quote data is only available for securities traded on the US markets.</p>
<p>Information obtained by this module may be covered by New York Exchange terms and conditions.</p> <h2>API_KEY</h2>
<p>&lt;https://www.stockdata.org/&gt; requires users to register and obtain an API key, which is also called a token. The token is a sequence of random characters.</p>
<p>The API key may be set by either providing a module specific hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable STOCKDATA_API_KEY.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>open</dt> 
 
<dt>high</dt> 
 
<dt>low</dt> 
 
<dt>last</dt> 
 
<dt>volume</dt> 
 
<dt>date</dt> 
 
<dt>currency</dt> 

</dl>
