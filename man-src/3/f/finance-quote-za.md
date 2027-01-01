---
title: "Finance::Quote::ZA(3)"
name: "finance-quote-za"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-za/"
description: "Finance::Quote::ZA – Obtain South African stock and prices from https://www.sharenet.co.za"
---

<p>Finance::Quote::ZA – Obtain South African stock and prices from https://www.sharenet.co.za</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q    = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch('za', 'AGL');</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about South African Stocks from www.sharenet.co.za.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'za' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p> <h2>LABELS RETURNED</h2>
<p>The following labels will be returned: success currency name price date isodate symbol last source exchange.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of sharenet.co.za is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
