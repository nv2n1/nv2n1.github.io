---
title: "Finance::Quote::Consorsbank(3)"
name: "finance-quote-consorsbank"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-consorsbank/"
description: "Finance::Quote::Consorsbank – Obtain quotes from Consorsbank."
---

<p>Finance::Quote::Consorsbank – Obtain quotes from Consorsbank.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Finance::Quote;
        $q = Finance::Quote-&gt;new;
        or
        $q = Finance::Quote-&gt;new("Consorsbank", "consorsbank" =&gt; { "EXCHANGE" =&gt; "Xetra" });
        %stockinfo = $q-&gt;fetch("consorsbank","DE0007664005"); # Only query consorsbank using ISIN.
        %stockinfo = $q-&gt;fetch("consorsbank","766400");       # Only query consorsbank using WKN.
        %stockinfo = $q-&gt;fetch("europe","DE0007664005");      # Failover to other sources OK.
        @exchanges = @{ $info{ "DE0007664005", "exchanges" } }; # List of available marketplaces</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information from Consorsbank (https://www.consorsbank.de).</p>
<p>It accepts ISIN or German WKN as requested symbol.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;Consorsbank&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides both the &quot;consorsbank&quot; and &quot;europe&quot; fetch methods. Please use the &quot;europe&quot; fetch method if you wish to have failover with other sources for European stock exchanges. Using the &quot;consorsbank&quot; method will guarantee that your information only comes from the Consorsbank service.</p> <h2>EXCHANGE</h2>
<p>https://www.consorsbank.de/ supports different market places. A default is not specified.</p>

<pre>  &quot;Xetra&quot; alias &quot;GER&quot;
  &quot;Tradegate&quot; alias &quot;GAT&quot;
  &quot;gettex&quot; alias &quot;TRO&quot;
  &quot;Berlin&quot; alias &quot;BER&quot;
  ... any many more ...
</pre>
<p>The EXCHANGE may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::Consorsbank:</p>
<p>symbol, wkn, isin, name, method, source, exchange, exchanges, currency, ask, bid, date, day_range, high, last, low, net, open, close, p_change, volume, year_range</p>
