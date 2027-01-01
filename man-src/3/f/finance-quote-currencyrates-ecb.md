---
title: "Finance::Quote::CurrencyRates::ECB(3)"
name: "finance-quote-currencyrates-ecb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-ecb/"
description: "Finance::Quote::CurrencyRates::ECB – Obtain currency rates from https://www.ecb.europa.eu"
---

<p>Finance::Quote::CurrencyRates::ECB – Obtain currency rates from https://www.ecb.europa.eu</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order =&gt; ['ECB']});
    $value = $q-&gt;currency('18.99 EUR', 'CAD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://www.ecb.europa.eu and provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>The European Central Bank provides a small list of currencies, quoted against the Euro. This module caches the table of rates for the lifetime of the Finance::Quote object after the first currency conversion.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://www.ecb.europa.eu is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
