---
title: "Finance::Quote::CurrencyRates::UniRate(3)"
name: "finance-quote-currencyrates-unirate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-unirate/"
description: "Finance::Quote::CurrencyRates::UniRate – Obtain currency rates from https://unirateapi.com"
---

<p>Finance::Quote::CurrencyRates::UniRate – Obtain currency rates from https://unirateapi.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order    =&gt; ['UniRate'],
                                                unirate  =&gt; {API_KEY =&gt; ...}});
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://unirateapi.com and provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>UniRate covers 1000+ currencies (fiat and crypto) with daily updates and a generous free tier. This module only uses the free /api/rates endpoint.</p>
<p>This module is not the default currency conversion module for a Finance::Quote object.</p> <h2>API_KEY</h2>
<p>https://unirateapi.com requires users to register and obtain an API key. The free tier covers the current-rate lookups used by this module.</p>
<p>The API key can be set by setting the environment variable &quot;UNIRATEAPI_API_KEY&quot; or by providing a 'unirate' hash inside the 'currency_rates' hash to Finance::Quote-&gt;new as in the synopsis above. An explicit value in the hash overrides the environment variable.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://unirateapi.com is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
