---
title: "Finance::Quote::NZX(3)"
name: "finance-quote-nzx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-nzx/"
description: "Finance::Quote::NZX – Obtain quotes from New Zealand's Exchange www.nzx.com"
---

<p>Finance::Quote::NZX – Obtain quotes from New Zealand's Exchange www.nzx.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch('nzx','MNW');</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from NZX &lt;https://www.nzx.com/&gt;.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::NZX: last, isin, name, currency, date, isodate</p> <h2>Terms &amp; Conditions</h2>
<p>Use of nzx.com is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
