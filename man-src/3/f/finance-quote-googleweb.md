---
title: "Finance::Quote::GoogleWeb(3)"
name: "finance-quote-googleweb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-googleweb/"
description: "Finance::Quote::GoogleWeb – Obtain quotes from Google Finance Web Pages"
---

<p>Finance::Quote::GoogleWeb – Obtain quotes from Google Finance Web Pages</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("googleweb", "aapl");  # Only query googleweb
    %info = $q-&gt;fetch("nyse", "ge");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://www.google.com/finance/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;googleweb&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;googleweb&quot;, &quot;bats&quot;, &quot;nyse&quot;, and &quot;nasdaq&quot; fetch methods.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>last</dt> 
 
<dt>date</dt> 
 
<dt>currency</dt> 
 
<dt>method</dt> 

</dl> <h2>AVAILABLE EXCHANGES</h2>
<p>While the Google Finance web pages contain price information from other stock exchanges, this module currently retrieves last trade prices for securities listed on the NYSE, American, BATS, and NASDAQ stock exchanges. U.S. Mutual Funds quotes can also be retrieved with this module.</p>
