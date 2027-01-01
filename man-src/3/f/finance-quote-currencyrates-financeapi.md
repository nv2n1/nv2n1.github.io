---
title: "Finance::Quote::CurrencyRates::FinanceAPI(3)"
name: "finance-quote-currencyrates-financeapi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-financeapi/"
description: "Finance::Quote::CurrencyRates::FinanceAPI – Obtain currency rates from https://yfapi.net/v8/finance/chart/."
---

<p>Finance::Quote::CurrencyRates::FinanceAPI – Obtain currency rates from https://yfapi.net/v8/finance/chart/.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt;
         {order =&gt; ['FinanceAPI'],
          financeapi =&gt; {API_KEY =&gt; ...}
         });
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://yfapi.net/v8/finance/chart/ provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module is not the default currency conversion module for a Finance::Quote object.</p> <h2>API_KEY</h2>
<p>https://financeapi.net requires users to register and obtain an API key.</p>
<p>The API key can be set by setting the Environment variable &quot;FINANCEAPI_API_KEY&quot; or providing a 'financeapi' hash inside the 'currency_rates' hash to Finance::Quote-&gt;new as in the above example.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://yfapi.net/v8/finance/chart/ is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
