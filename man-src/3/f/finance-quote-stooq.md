---
title: "Finance::Quote::Stooq(3)"
name: "finance-quote-stooq"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-stooq/"
description: "Finance::Quote::stooq – Obtain quotes from stooq Stock Exchange."
---

<p>Finance::Quote::stooq – Obtain quotes from stooq Stock Exchange.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("stooq", "ISLN.UK");  # Only query stooq
    %info = $q-&gt;fetch("poland", "LRQ");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://stooq.com/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;stooq&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;stooq&quot;, &quot;poland&quot;, and &quot;europe&quot; fetch methods.</p>
<p>Information obtained by this module may be covered by Warsaw Stock Exchange terms and conditions.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>open</dt> 
 
<dt>high</dt> 
 
<dt>low</dt> 
 
<dt>last</dt> 
 
<dt>bid</dt> 
 
<dt>ask</dt> 
 
<dt>date</dt> 
 
<dt>currency</dt> 

</dl> <h2>Caveat</h2>
<p>When accessed from Europe the website requires cookie consent. Many of the cookies are set via Google's &quot;Google's Privacy &amp; messaging tool (formerly known as Google Funding Choices)&quot;. It may be necessary to manually capture cookies in a browser and replace the values in this module.</p>
