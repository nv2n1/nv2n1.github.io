---
title: "Finance::Quote::NSEIndia(3)"
name: "finance-quote-nseindia"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-nseindia/"
description: "Finance::Quote::NSEIndia – Obtain quotes from NSE India."
---

<p>Finance::Quote::NSEIndia – Obtain quotes from NSE India.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Finance::Quote;
  $q = Finance::Quote-&gt;new();
  %info = $q-&gt;fetch('nseindia', 'TCS'); # Only query NSE.
  %info = $q-&gt;fetch('india', 'TCS'); # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about shares listed on the National Stock Exchange of India Ltd. Source is the daily bhav copy (zipped CSV).</p>
<p>This module provides both the &quot;nseindia&quot; and &quot;india&quot; fetch methods. Please use the &quot;india&quot; fetch method if you wish to have failover with other sources for Indian stocks (such as BSE).</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::NSEIndia: close, last, high, low, open, prevclose, exchange, name</p> <h2>SEE ALSO</h2>
<p>National Stock Exchange of India Ltd., http://www.nseindia.com/</p>
