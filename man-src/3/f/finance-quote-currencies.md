---
title: "Finance::Quote::Currencies(3)"
name: "finance-quote-currencies"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-currencies/"
description: "Finance::Quote::Currencies – List of currencies from iban.com"
---

<p>Finance::Quote::Currencies – List of currencies from iban.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote::Currencies;
    my $currencies = Finance::Quote::Currencies::known_currencies();
    # Grab the latest list
    my $live_currencies = Finance::Quote::Currencies::fetchive_currencies();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a list of known currencies from iban.com.</p>
<p>known_currencies returns a cached currency information stored in this module.</p>
<p>fetch_live_currencies is a function that fetches the latest currency information.</p>
<p>Both functions return a hash</p>

<pre>    {CODE =&gt; {'name'    =&gt; 'Currency Name', 
              'country' =&gt; ['List of countries known to use this currency'],
              'number'  =&gt; 'ISO 4217 currency code'}}
</pre> <h2>CACHE DATE</h2>
<p>The currency list stored in this module was last copied from the live site Oct 2020.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Currency information fetched through this module is bound by terms and conditons available at https://www.iban.com/terms.</p> <h2>AUTHORS</h2>
<pre>  Bradley Dean &lt;bjdean@bjdean.id.au&gt; - Original Yahoo version
</pre>
