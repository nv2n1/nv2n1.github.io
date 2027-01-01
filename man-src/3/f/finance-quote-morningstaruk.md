---
title: "Finance::Quote::MorningstarUK(3)"
name: "finance-quote-morningstaruk"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-morningstaruk/"
description: "Finance::Quote::MorningstarUK – Obtain UK Unit Trust quotes from morningstar.co.uk."
---

<p>Finance::Quote::MorningstarUK – Obtain UK Unit Trust quotes from morningstar.co.uk.</p> <h2>SYNOPSIS</h2>
<pre><code>    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("mstaruk","&lt;isin&gt; ...");  # Only query morningstar.co.uk using ISINs
    %info = $q-&gt;fetch("ukfunds","&lt;isin&gt; ...");  # Failover to other sources</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the MorningStar Funds service, http://morningstar.com/uk/. There are many UK Unit Trusts and OEICs quoted, as well as many Offshore Funds and Exhange Traded Funds (ETFs). It converts any funds quoted in GBX (pence) to GBP, dividing the price by 100 in the process.</p>
<p>Funds are identified by their ISIN code.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;mstaruk&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information obtained by this module may be covered by funds.ft.com terms and conditions See http://morningstar.co.ukfor details.</p> <h3>Stocks And Indices</h3>
<p>This module provides both the &quot;mstaruk&quot; and &quot;ukfunds&quot; fetch methods for fetching UK and Offshore Unit Trusts and OEICs prices and other information from funds.ft.com. Please use the &quot;ukfunds&quot; fetch method if you wish to have failover with future sources for UK and Offshore Unit Trusts and OEICs - the author has plans to develop Finance::Quote modules for other source providing unit trust prices. Using the &quot;mstaruk&quot; method will guarantee that your information only comes from the morningstar.co.uk website.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::MorningstarUK :</p>

<pre>    name, currency, last, date, time, price, nav, source, method,
    iso_date, net, p_change, success, errormsg.
</pre> <h2>SEE ALSO</h2>
<p>Morning Star websites, http://morningstar.co.uk</p> <h2>AUTHOR</h2>
<p>Martin Sadler, &lt;martinsadler@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Martin Sadler</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
