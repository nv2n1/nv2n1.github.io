---
title: "Finance::Quote::CurrencyRates::AlphaVantage(3)"
name: "finance-quote-currencyrates-alphavantage"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-alphavantage/"
description: "Finance::Quote::CurrencyRates::AlphaVantage – Obtain currency rates from https://www.alphavantage.co"
---

<p>Finance::Quote::CurrencyRates::AlphaVantage – Obtain currency rates from https://www.alphavantage.co</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order        =&gt; ['AlphaVantage'],
                                                alphavantage =&gt; {API_KEY =&gt; ...}});
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://www.alphavantage.co and provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module is the default currency conversion module for a Finance::Quote object.</p> <h2>API_KEY</h2>
<p>https://www.alphavantage.co requires users to register and obtain an API key, which is also called a token.</p>
<p>The API key may be set by either providing a alphavantage hash inside the currency_rates hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable ALPHAVANTAGE_API_KEY.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://www.alphavantage.co is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
