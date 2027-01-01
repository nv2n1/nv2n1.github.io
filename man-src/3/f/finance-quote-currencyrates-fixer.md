---
title: "Finance::Quote::CurrencyRates::Fixer(3)"
name: "finance-quote-currencyrates-fixer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-fixer/"
description: "Finance::Quote::CurrencyRates::Fixer – Obtain currency rates from https://fixer.io"
---

<p>Finance::Quote::CurrencyRates::Fixer – Obtain currency rates from https://fixer.io</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order =&gt; ['Fixer'],
                                                fixer =&gt; {API_KEY =&gt; ...}});
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://fixer.io and provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module caches the currency rates for the lifetime of the quoter object, unless 'cache =&gt; 0' is included in the 'fixer' options hash.</p> <h2>API_KEY</h2>
<p>https://fixer.io requires users to register and obtain an API key.</p>
<p>The API key can be set by setting the Environment variable &quot;FIXER_API_KEY&quot; or providing a 'fixer' hash inside the 'currency_rates' hash to Finance::Quote-&gt;new as in the above example.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://fixer.io is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
