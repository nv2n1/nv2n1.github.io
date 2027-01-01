---
title: "Finance::Quote::FTfunds(3)"
name: "finance-quote-ftfunds"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-ftfunds/"
description: "Finance::Quote::FTfunds – Obtain UK Unit Trust quotes from FT.com (Financial Times)."
---

<p>Finance::Quote::FTfunds – Obtain UK Unit Trust quotes from FT.com (Financial Times).</p> <h2>SYNOPSIS</h2>
<pre><code>    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch("ftfunds","&lt;isin&gt; ...");  # Only query FT.com using ISINs</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the Financial Times Funds service, http://funds.ft.com. There are over 47,000 UK Unit Trusts and OEICs quoted, as well as many Offshore Funds and Exhange Traded Funds (ETFs). It converts any funds quoted in GBX (pence) to GBP, dividing the price by 100 in the process.</p>
<p>Funds are identified by their ISIN code, a 12 character alphanumeric code. Although the web site also allows searching by fund name, this version of Finance::Quote::FTfunds only implements ISIN lookup. To determine the ISIN for funds of interest to you, visit the funds.ft.com site and use the flexible search facilities to identify the funds of interest. The factsheet display for any given fund displays the ISIN along with other useful information.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;ftfunds&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information obtained by this module may be covered by funds.ft.com terms and conditions See http://funds.ft.com/ and http://ft.com for details.</p> <h3>Stocks And Indices</h3>
<p>This module provides both the &quot;ftfunds&quot; and &quot;ukfunds&quot; fetch methods for fetching UK and Offshore Unit Trusts and OEICs prices and other information from funds.ft.com. Please use the &quot;ukfunds&quot; fetch method if you wish to have failover with future sources for UK and Offshore Unit Trusts and OEICs - the author has plans to develop Finance::Quote modules for the London Stock Exchange and Morningstar unit trust services. Using the &quot;ftfunds&quot; method will guarantee that your information only comes from the funds.ft.com website.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::ftfunds :</p>

<pre>    name, currency, last, date, time, price, nav, source, method,
    iso_date, net, p_change, success, errormsg.
</pre> <h2>SEE ALSO</h2>
<p>Financial Times websites, http://ft.com and http://funds.ft.com</p> <h2>AUTHOR</h2>
<p>Martin Sadler, &lt;martinsadler@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Martin Sadler</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
