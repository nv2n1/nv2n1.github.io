---
title: "Finance::Quote::CurrencyRates::CurrencyFreaks(3)"
name: "finance-quote-currencyrates-currencyfreaks"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-currencyfreaks/"
description: "Finance::Quote::CurrencyRates::CurrencyFreaks – Obtain currency rates from CurrencyFreaks."
---

<p>Finance::Quote::CurrencyRates::CurrencyFreaks – Obtain currency rates from CurrencyFreaks.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new(currency_rates =&gt;
        {order =&gt; ['CurrencyFreaks'], currencyfreaks =&gt; {API_KEY =&gt; ...} } );
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://currencyfreaks.com/ provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module is not the default currency conversion module for a Finance::Quote object.</p> <h2>API_KEY</h2>
<p>https://currencyfreaks.com/ requires users to register and obtain an API key, which is also called a token.</p>
<p>The API key may be set by either providing a currencyfreaks hash inside the currency_rates hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable CURRENCYFREAKS_API_KEY.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://currencyfreaks.com/ is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
