---
title: "Finance::Quote::CurrencyRates::YahooJSON(3)"
name: "finance-quote-currencyrates-yahoojson"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencyrates-yahoojson/"
description: "Finance::Quote::CurrencyRates::YahooJSON – Obtain currency rates from https://query2.finance.yahoo.com/v11/finance/quoteSummary/...?modules=price"
---

<p>Finance::Quote::CurrencyRates::YahooJSON – Obtain currency rates from https://query2.finance.yahoo.com/v11/finance/quoteSummary/...?modules=price</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    
    $q = Finance::Quote-&gt;new(currency_rates =&gt; {order =&gt; ['YahooJSON']});
    $value = $q-&gt;currency('18.99 EUR', 'USD');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches currency rates from https://query2.finance.yahoo.com/v11/finance/quoteSummary/...?modules=price provides data to Finance::Quote to convert the first argument to the equivalent value in the currency indicated by the second argument.</p>
<p>This module is not the default currency conversion module for a Finance::Quote object.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of https://query2.finance.yahoo.com/v11/finance/quoteSummary/...?modules=price is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
