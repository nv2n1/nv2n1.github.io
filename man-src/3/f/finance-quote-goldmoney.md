---
title: "Finance::Quote::GoldMoney(3)"
name: "finance-quote-goldmoney"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-goldmoney/"
description: "Finance::Quote::GoldMoney – obtain spot rates from GoldMoney."
---

<p>Finance::Quote::GoldMoney – obtain spot rates from GoldMoney.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %rates = $q-&gt;fetch('goldmoeny','gold', 'silver', 'platinum');</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains current spot rates for 'gold', 'silver' and 'platinum' from Goldmoney (http://www.goldmoney.com). All other symbols are ignored.</p>
<p>Information returned by this module is governed by Net Transactions Ltd.'s terms and conditions. This module is *not* affiliated with the company in any way. Use at your own risk.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned by Finance::Quote::GoldMoney:</p>

<pre>        - exchange
        - name
        - date, time
        - price (per gram),
    - currency
</pre> <h2>SEE ALSO</h2>
<p>GoldMoney (Net Transactions Ltd.), http://www.goldmoney.com/</p>
