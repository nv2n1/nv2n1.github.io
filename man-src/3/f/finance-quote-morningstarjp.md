---
title: "Finance::Quote::MorningstarJP(3)"
name: "finance-quote-morningstarjp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-morningstarjp/"
description: "Finance::Quote::MorninstarJP – Obtain quotes from from Morningstar (Japan)"
---

<p>Finance::Quote::MorninstarJP – Obtain quotes from from Morningstar (Japan)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch("morningstarjp", "2009100101");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from Morningstar (Japan), &lt;http://www.wealthadvisor.co.jp/&gt;.</p>
<p>Information returned by this module is governed by Morningstar (Japan)'s terms and conditions.</p> <h2>FUND SYMBOLS</h2>
<p>Use the numeric symbol shown in the URL on the &quot;SnapShot&quot; page of the security of interest.</p>
<p>e.g. For &lt;https://www.wealthadvisor.co.jp/snapshot/2009100101&gt;, one would supply 2009100101 as the symbol argument on the fetch API call.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::MorningstarJP: nav, isin, symbol, name, currency.</p> <h2>Terms &amp; Conditions</h2>
<p>Use of apl.wealthadvisor.jp is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p> <h2>SEE ALSO</h2>
<p>Morningstar (Japan), &lt;http://www.wealthadvisor.co.jp/&gt;</p>
