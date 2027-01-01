---
title: "Finance::Quote::Comdirect(3)"
name: "finance-quote-comdirect"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-comdirect/"
description: "Finance::Quote::Comdirect – Obtain quotes from https://www.comdirect.de"
---

<p>Finance::Quote::Comdirect – Obtain quotes from https://www.comdirect.de</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    or
    $q = Finance::Quote-&gt;new("Comdirect", "comdirect" =&gt; { "EXCHANGE" =&gt; "Xetra" });
    %info = Finance::Quote-&gt;fetch('comdirect', 'DE0007664039');
    %info = Finance::Quote-&gt;fetch('comdirect', 'Volkswagen');
    %info = Finance::Quote-&gt;fetch('comdirect', 'VWAGY');
    @exchanges = @{ $info{ "VWAGY", "exchanges" } }; # List of available marketplaces</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://www.comdirect.de.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'Comdirect' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p> <h2>EXCHANGE</h2>
<p>https://www.comdirect.de/ supports different marketplaces:</p>

<pre>  &quot;gettex&quot;
  &quot;Xetra&quot;
  &quot;Frankfurt&quot;
  &quot;Tradegate&quot;
  ... any many more ...
</pre>
<p>The EXCHANGE may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::Comdirect: isodate, time, last, currency, open, high, low, name, isin, wkn, p_change, ask, bid, method, exchange, success, exchanges</p> <h2>TERMS &amp; CONDITIONS</h2>
<p>Use of www.comdirect.de is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
