---
title: "Finance::Quote::SwissFundData(3)"
name: "finance-quote-swissfunddata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-swissfunddata/"
description: "Finance::Quote::SwissFindData – Obtain CH Unit Trust quotes from swissfunddata.ch."
---

<p>Finance::Quote::SwissFindData – Obtain CH Unit Trust quotes from swissfunddata.ch.</p> <h2>SYNOPSIS</h2>
<pre><code>    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch("swissfunddata","&lt;isin&gt; ...");  # Only query swissfunddata.ch using ISINs</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from the SwissFindData Funds service, https://swissfunddata.ch/.</p>
<p>Funds are identified by their ISIN code.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;swissfunddata&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>Information obtained by this module may be covered by SwissFundData terms and conditions. See https://swissfunddata.ch/ for details.</p> <h3>Stocks And Indices</h3>
<p>This module provides the &quot;swissfunddata&quot; fetch method for fetching CH Unit Trusts and OEICs prices and other information from swissfunddata.ch.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::swissfunddata :</p>

<pre>    name, isin, nav, currency, date, isodate, method, success, errormsg.
</pre> <h2>SEE ALSO</h2>
<p>SwissFundData websites, https://www.swissfunddata.ch</p> <h2>AUTHOR</h2>
<p>Manuel Friedli, &lt;manuel@fritteli.ch&gt; Based heavily on the work of Martin Sadler &lt;martinsadler@users.sourceforge.net&gt;, many thanks!</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2025 by Manuel Friedli</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
