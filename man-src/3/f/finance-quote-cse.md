---
title: "Finance::Quote::CSE(3)"
name: "finance-quote-cse"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-cse/"
description: "Finance::Quote::CSE – Obtain quotes from Colombo Stock Exchange in Sri Lanka"
---

<p>Finance::Quote::CSE – Obtain quotes from Colombo Stock Exchange in Sri Lanka</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch('cse', 'YORK.N0000');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the Colombo Stock Exchange (CSE) in Sri Lanka http://www.cse.lk.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'CSE' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::CSE : isin close last high low cap change p_change name symbol currency method symbol date isodate</p> <h2>TERMS &amp; CONDITIONS</h2>
<p>Use of www.cse.lk is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
