---
title: "Finance::Quote::Sinvestor(3)"
name: "finance-quote-sinvestor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-sinvestor/"
description: "Finance::Quote::Sinvestor – Obtain quotes from S-Investor platform."
---

<p>Finance::Quote::Sinvestor – Obtain quotes from S-Investor platform.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    or
    $q = Finance::Quote-&gt;new('Sinvestor', 'sinvestor' =&gt; {INST_ID =&gt; 'your institute id'});
    or
    $q = Finance::Quote-&gt;new('Sinvestor', 'sinvestor' =&gt; {EXCHANGE =&gt; 'Xetra'});
    %info = Finance::Quote-&gt;fetch("Sinvestor", "DE000ENAG999");  # Only query Sinvestor
    %info = Finance::Quote-&gt;fetch("europe", "brd");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://s-investor.de/, the investment platform of the German Sparkasse banking group. It fetches share prices from various marketplaces. The marketplace is returned in the &quot;exchange&quot; field.</p>
<p>Suitable for shares, ETFs and funds that are traded in Germany.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;Sinvestor&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;Sinvestor&quot; and &quot;europe&quot; fetch methods.</p>
<p>Information obtained by this module may be covered by s-investor.de terms and conditions.</p> <h2>EXCHANGE</h2>
<p>https://www.s-investor.de/ supports different market places. A default is not specified.</p>

<pre>  &quot;Xetra&quot; alias &quot;GER&quot;
  &quot;Tradegate&quot; alias &quot;TDG&quot;
  &quot;gettex&quot; alias &quot;GTX&quot;
  &quot;Berlin&quot; alias &quot;BER&quot;
  ... any many more ...
</pre>
<p>The EXCHANGE may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>INST_ID</h2>
<p>https://s-investor.de/ supports different institute IDs. The default value &quot;0000057&quot; is used (Krefeld) if no institute ID is provided. A list of institute IDs is provided here: https://web.s-investor.de/app/webauswahl.jsp</p>
<p>The INST_ID may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned: currency exchange exchanges last method source success symbol isin date time volume price close open low high change p_change ask bid</p>
