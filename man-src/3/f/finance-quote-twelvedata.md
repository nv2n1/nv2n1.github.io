---
title: "Finance::Quote::TwelveData(3)"
name: "finance-quote-twelvedata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-twelvedata/"
description: "Finance::Quote::TwelveData – Obtain quotes from https://twelvedata.com"
---

<p>Finance::Quote::TwelveData – Obtain quotes from https://twelvedata.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new('TwelveData', twelvedata =&gt; {API_KEY =&gt; 'your-twelvedata-api-key'});
    %info = $q-&gt;fetch('twelvedata', 'IBM', 'AAPL');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://twelvedata.com.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;TwelveData&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;twelvedata&quot; fetch method.</p> <h2>API_KEY</h2>
<p>https://twelvedata.com requires users to register and obtain an API key, which is a secret value written in hexidecimal.</p>
<p>The API key may be set by either providing a module specific hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable TWELVEDATA_API_KEY.</p> <h3>FREE KEY LIMITS</h3>
<p>The TwelveData free key limits usage to:</p>
<dl> 
<dt>800 queries per day</dt> 
 
<dt>8 queries per minute</dt> 

</dl> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::TwelveData : <br/> symbol name exchange currency isodate currency open high low close last</p>
