---
title: "Finance::Quote::Union(3)"
name: "finance-quote-union"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-union/"
description: "Finance::Quote::Union – Obtain quotes from UNION (Union Investment)."
---

<p>Finance::Quote::Union	- Obtain quotes from UNION (Union Investment).</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch("unionfunds","DE0008491002");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about UNION managed funds.</p>
<p>Information returned by this module is governed by UNION's terms and conditions.</p>
<p>Note that previous versions of the module required the WKN, now the ISIN is needed as symbol value.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::UNION:</p>
<dl> 
<dt>exchange</dt> 
 
<dt>name</dt> 
 
<dt>date</dt> 
 
<dt>price</dt> 
 
<dt>last</dt> 

</dl> <h2>SEE ALSO</h2>
<p>UNION (Union Investment), https://www.union-investment.de/</p>
