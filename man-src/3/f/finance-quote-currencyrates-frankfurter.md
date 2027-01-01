---
title: "Finance::Quote::CurrencyRates::Frankfurter(3)"
name: "finance-quote-currencyrates-frankfurter"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-frankfurter/"
description: "Finance::Quote::CurrencyRates::Frankfurter – Obtain currency rates from https://api.frankfurter.dev/v2/rate/"
---

<p>Finance::Quote::CurrencyRates::Frankfurter – Obtain currency rates from https://api.frankfurter.dev/v2/rate/</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order =&gt; ['Frankfurter']});
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://api.frankfurter.dev/v2/rate/... provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module is not the default currency conversion module for a Finance::Quote object. It can be utilized by setting the environment variable FQ_CURRENCY=Frankfurter.</p> <h2>API_KEY</h2>
<p>Currently, https://api.frankfurter.dev/v2/rate/... does not require an API Key.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://api.frankfurter.dev/v2/rate is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
