---
title: "Finance::Quote::TMX(3)"
name: "finance-quote-tmx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-tmx/"
description: "Finance::Quote::TMX – Obtain quotes from the Toronto Stock Exchange (https://money.tmx.com)"
---

<p>Finance::Quote::TMX – Obtain quotes from the Toronto Stock Exchange (https://money.tmx.com)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch('tmx','NT-T');   # Only query TMX
    %stockinfo = $q-&gt;fetch('canada','NT');  # Failover to other Canadian sources</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from the Toronto Stock Exchange, https://money.tmx.com.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'TMX' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned by Finance::Quote::TMX: name, exchange, volume, open, high, low, cap, close, year_range, symbol, last, p_change</p> <h2>TERMS &amp; CONDITIONS</h2>
<p>Use of money.tmx.com is governed by any terms &amp; conditions of that site and its data provider quotemedia.com.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
