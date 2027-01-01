---
title: "Finance::Quote::OnVista(3)"
name: "finance-quote-onvista"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-onvista/"
description: "Finance::Quote::OnVista – Obtain quotes from Frankfurt Stock Exchange."
---

<p>Finance::Quote::OnVista – Obtain quotes from Frankfurt Stock Exchange.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    or
    $q = Finance::Quote-&gt;new("OnVista", "onvista" =&gt; { "EXCHANGE" =&gt; "Xetra" });
    %info = $q-&gt;fetch("onvista", "sap");  # Only query onvista
    @exchanges = @{ $info{ "sap", "exchanges" } }; # List of available marketplaces</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://onvista.de/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;onvista&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;onvista&quot; fetch methods. It was written to replace a non-working Tradeville.pm module.</p>
<p>Information obtained by this module may be covered by Frankfurt Stock Exchange terms and conditions.</p> <h2>EXCHANGE</h2>
<p>https://onvista.de/ supports different market places. A default is not specified.</p>

<pre>  &quot;Xetra&quot; alias &quot;GER&quot;
  &quot;Tradegate&quot; alias &quot;GAT&quot;
  &quot;gettex&quot; alias &quot;TRO&quot;
  &quot;London Stock Exchange&quot; alias &quot;LSE&quot;
  ... any many more ...
</pre>
<p>The EXCHANGE may be set by providing a module specific hash to Finance::Quote-&gt;new as in the above example (optional).</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<dl> 
<dt>name</dt> 
 
<dt>symbol</dt> 
 
<dt>isin</dt> 
 
<dt>wkn</dt> 
 
<dt>open</dt> 
 
<dt>close</dt> 
 
<dt>high</dt> 
 
<dt>low</dt> 
 
<dt>price</dt> 
 
<dt>bid</dt> 
 
<dt>ask</dt> 
 
<dt>date</dt> 
 
<dt>time</dt> 
 
<dt>currency</dt> 
 
<dt>change</dt> 
 
<dt>p_change</dt> 
 
<dt>source</dt> 

</dl>
