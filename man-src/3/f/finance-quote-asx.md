---
title: "Finance::Quote::ASX(3)"
name: "finance-quote-asx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-asx/"
description: "Finance::Quote::ASX – Obtain quotes from the Australian Stock Exchange."
---

<p>Finance::Quote::ASX – Obtain quotes from the Australian Stock Exchange.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Finance::Quote;
        $q = Finance::Quote-&gt;new;
        %stockinfo = $q-&gt;fetch("asx","BHP");       # Only query ASX.
        %stockinfo = $q-&gt;fetch("australia","BHP"); # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from the Australian Stock Exchange http://www.asx.com.au/. Data for all Australian listed securities and indices is available. Indexes start with the letter 'X'. For example, the All Ordinaries is &quot;XAO&quot;. But some securities also start with the letter 'X'.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;ASX&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides both the &quot;asx&quot; and &quot;australia&quot; fetch methods. Please use the &quot;australia&quot; fetch method if you wish to have failover with other sources for Australian stocks (such as Yahoo). Using the &quot;asx&quot; method will guarantee that your information only comes from the Australian Stock Exchange.</p>
<p>Information returned by this module is governed by the Australian Stock Exchange's terms and conditions.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::ASX: bid, offer, open, high, low, last, net, p_change, volume, and price.</p> <h2>SEE ALSO</h2>
<p>Australian Stock Exchange, http://www.asx.com.au/</p>
<p>Finance::Quote::Yahoo::Australia.</p>
