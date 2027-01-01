---
title: "Finance::Quote::SIX(3)"
name: "finance-quote-six"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-six/"
description: "Finance::Quote::SIX – Obtain quotes from the Swiss Stock Exchange"
---

<p>Finance::Quote::SIX – Obtain quotes from the Swiss Stock Exchange</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch('six', 'NESN');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the Swiss Stock Exchange, https://www.six-group.com.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'SIX' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::SIX : isin name currency date isodate ask close high low open volume success</p> <h2>TERMS &amp; CONDITIONS</h2>
<p>Use of www.six-group.com is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
