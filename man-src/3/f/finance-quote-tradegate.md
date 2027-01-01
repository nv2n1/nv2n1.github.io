---
title: "Finance::Quote::Tradegate(3)"
name: "finance-quote-tradegate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-tradegate/"
description: "Finance::Quote::Tradegate – Obtain quotes from S-Investor platform."
---

<p>Finance::Quote::Tradegate – Obtain quotes from S-Investor platform.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    or
    $q = Finance::Quote-&gt;new('Tradegate', 'tradegate' =&gt; {INST_ID =&gt; 'your institute id'});
    %info = Finance::Quote-&gt;fetch("Tradegate", "DE000ENAG999");  # Only query Tradegate
    %info = Finance::Quote-&gt;fetch("europe", "brd");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://s-investor.de/, the investment platform of the German Sparkasse banking group. It fetches share prices from tradegate, a major German trading platform.</p>
<p>Suitable for shares and ETFs that are traded in Germany.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;Tradegate&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;Tradegate&quot; and &quot;europe&quot; fetch methods.</p>
<p>Information obtained by this module may be covered by s-investor.de terms and conditions.</p> <h2>INST_ID</h2>
<p>https://s-investor.de/ supports different institute IDs. The default value &quot;0000057&quot; is used (Krefeld) if no institute ID is provided. A list of institute IDs is provided here: https://web.s-investor.de/app/webauswahl.jsp</p>
<p>The INST_ID may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned: currency exchange last method success symbol isin date time volume price close open low high change p_change</p>
