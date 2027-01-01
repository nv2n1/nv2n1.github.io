---
title: "Finance::Quote::Fondsweb(3)"
name: "finance-quote-fondsweb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-fondsweb/"
description: "Finance::Quote::Fondsweb – Obtain price data from Fondsweb (Germany)"
---

<p>Finance::Quote::Fondsweb – Obtain price data from Fondsweb (Germany)</p> <h2>VERSION</h2>
<p>This documentation describes version 1.00 of Fondsweb.pm, December 28, 2018.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("fondsweb", "LU0804734787");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from Fondsweb (Germany), &lt;https://www.fondsweb.com/&gt;.</p>
<p>Information returned by this module is governed by Fondsweb (Germany)'s terms and conditions.</p> <h2>FUND SYMBOLS</h2>
<p>Use the ISIN number</p>
<p>e.g. For &lt;https://www.fondsweb.com/de/LU0804734787&gt;, one would supply LU0804734787 as the symbol argument on the fetch API call.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned by Finance::Quote::Fondsweb:</p>
<p>- currency - date - isin - isodate - last - method - name - nav - type</p> <h2>REQUIREMENTS</h2>
<pre> Perl 5.012
 HTML::TableExtract
 HTML::TreeBuilder::XPath
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Inspired by other modules already present with Finance::Quote</p> <h2>AUTHOR</h2>
<p>Diego Marcolungo</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2018, Diego Marcolungo.</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>DISCLAIMER</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p>Fondsweb (Germany), &lt;https://www.fondsweb.com/&gt;</p>
