---
title: "Finance::Quote::CurrencyRates::OpenExchange(3)"
name: "finance-quote-currencyrates-openexchange"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-openexchange/"
description: "Finance::Quote::CurrencyRates::OpenExchange – Obtain currency rates from https://openexchangerates.org"
---

<p>Finance::Quote::CurrencyRates::OpenExchange – Obtain currency rates from https://openexchangerates.org</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt;
           {order =&gt; ['OpenExchange'], openexchange =&gt; {API_KEY =&gt; ...}}
         );
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://openexchangerates.org and provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module caches the currency rates for the lifetime of the quoter object, unless 'cache =&gt; 0' is included in the 'openexchange' options hash.</p> <h2>Currency Module Selection</h2>
<p>The Finance::Quote currency method to be used can also be selected by setting the environment variable FQ_CURRENCY.</p>

<pre>    export FQ_CURRENCY=OpenExchange
</pre> <h2>API_KEY</h2>
<p>https://openexchangerates.org requires users to register and obtain an API key. Their free plan allows 1000 queries per month.</p>
<p>The API key can be set by setting the environment variable OPENEXCHANGE_API_KEY or by providing a 'openexchange' hash inside the 'currency_rates' hash to Finance::Quote-&gt;new as in the above example.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://openexchangerates.org is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
