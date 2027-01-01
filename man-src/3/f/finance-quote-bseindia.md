---
title: "Finance::Quote::BSEIndia(3)"
name: "finance-quote-bseindia"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-bseindia/"
description: "Finance::Quote::BSEIndia – Obtain quotes from BSE (India)."
---

<p>Finance::Quote::BSEIndia – Obtain quotes from BSE (India).</p> <h2>SYNOPSIS</h2>
<pre><code>  use Finance::Quote;
  $q = Finance::Quote-&gt;new();
  %info = $q-&gt;fetch('bseindia', 'INE001A01036'); # Only query BSE.
  %info = $q-&gt;fetch('india', 'INE001A01036'); # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about shares listed on the BSE (India). Source is the daily bhav copy (zipped CSV).</p>
<p>This module provides both the &quot;bseindia&quot; and &quot;india&quot; fetch methods. Please use the &quot;india&quot; fetch method if you wish to have failover with other sources for Indian stocks (such as NSE).</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::BSEIndia: close, last, high, low, open, prevclose, exchange, name</p> <h2>SEE ALSO</h2>
<p>BSE (formerly known as Bombay Stock Exchange Ltd.), http://www.bseindia.com/</p>
