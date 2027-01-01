---
title: "Finance::Quote::MorningstarCH(3)"
name: "finance-quote-morningstarch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-morningstarch/"
description: "Finance::Quote::MorningstarCH – Obtain CH Unit Trust quotes from morningstar.ch."
---

<p>Finance::Quote::MorningstarCH – Obtain CH Unit Trust quotes from morningstar.ch.</p> <h2>SYNOPSIS</h2>
<pre><code>    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("morningstarch","&lt;isin&gt; ...");  # Only query morningstar.ch using ISINs</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the MorningStar Funds service, https://morningstar.com/ch/.</p>
<p>Funds are identified by their ISIN code.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;morningstarch&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information obtained by this module may be covered by Morningstar terms and conditions See https://morningstar.ch/ for details.</p> <h3>Stocks And Indices</h3>
<p>This module provides the &quot;morningstarch&quot; fetch method for fetching CH Unit Trusts and OEICs prices and other information from morningstar.ch.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::MorningstarCH :</p>

<pre>    name, currency, last, date, time, price, nav, source, method,
    iso_date, net, p_change, success, errormsg.
</pre> <h2>SEE ALSO</h2>
<p>Morning Star websites, https://morningstar.ch</p> <h2>AUTHOR</h2>
<p>Manuel Friedli, &lt;manuel@fritteli.ch&gt; Based heavily on the work of Martin Sadler, &lt;martinsadler@users.sourceforge.net&gt;, many thanks!</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2019, 2025 by Manuel Friedli</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
