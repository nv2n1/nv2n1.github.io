---
title: "Finance::Quote::FinanceAPI(3)"
name: "finance-quote-financeapi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-financeapi/"
description: "Finance::Quote::FinanceAPI – Obtain quotes from financeapi.net."
---

<p>Finance::Quote::FinanceAPI – Obtain quotes from financeapi.net.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    # API Key passed during object creation
    $q = Finance::Quote-&gt;new('FinanceAPI', financeapi =&gt; {API_KEY =&gt; 'your-financeapi-api-key'});
    # FINANCEAPI_API_KEY environment variable set
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("financeapi", "AAPL");  # Only query financeapi</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://financeapi.net/&gt;. The API URL is https://yfapi.net/.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;financeapi&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;financeapi&quot; fetch method. In addition it advertises &quot;nyse&quot;, &quot;usa&quot;, and &quot;nasdaq&quot;.</p> <h2>API_KEY</h2>
<p>&lt;https://financeapi.net/&gt; requires users to register for an API Key (token). The free &quot;Basic&quot; API Key allows 100 queries per day and a 300 per minute rate.</p>
<p>The API key may be set by either providing a module specific hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable FINANCEAPI_API_KEY.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>open</dt> 
 
<dt>high</dt> 
 
<dt>low</dt> 
 
<dt>price</dt> 
 
<dt>date</dt> 
 
<dt>volume</dt> 
 
<dt>currency</dt> 

</dl>
