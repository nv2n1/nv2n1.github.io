---
title: "Finance::Quote::BVB(3)"
name: "finance-quote-bvb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-bvb/"
description: "Finance::Quote::BVB – Obtain quotes from Bucharest Stock Exchange."
---

<p>Finance::Quote::BVB – Obtain quotes from Bucharest Stock Exchange.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch("bvb", "tlv");  # Only query bvb
    %info = $q-&gt;fetch("romania", "brd");     # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://bvb.ro/&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;bvb&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides &quot;bvb&quot;, &quot;tradeville&quot;, &quot;romania&quot;, and &quot;europe&quot; fetch methods. It was written to replace a non-working Tradeville.pm module.</p>
<p>Information obtained by this module may be covered by Bucharest Stock Exchange terms and conditions.</p> <h2>LABELS RETURNED</h2>
<p>The following labels are returned:</p>
<ul> <li>name</li> <li>symbol</li> <li>open</li> <li>high</li> <li>low</li> <li>price</li> <li>bid</li> <li>ask</li> <li>date</li> <li>currency (always RON)</li>
</ul>
