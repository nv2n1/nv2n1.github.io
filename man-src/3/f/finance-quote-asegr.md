---
title: "Finance::Quote::ASEGR(3)"
name: "finance-quote-asegr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-asegr/"
description: "Finance::Quote::ASEGR – Obtain quotes from Athens Exchange Group"
---

<p>Finance::Quote::ASEGR – Obtain quotes from Athens Exchange Group</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = Finance::Quote-&gt;fetch("asegr","minoa");  # Only query ASEGR
    %info = Finance::Quote-&gt;fetch("greece","aaak");  # Failover to other sources OK.</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://www.athexgroup.gr.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing 'asegr' in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides both the 'asegr' and 'greece' fetch methods.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned:</p>
<dl> 
<dt>symbol</dt> 
 
<dt>method</dt> 
 
<dt>instrument</dt> 
 
<dt>name</dt> 
 
<dt>isin</dt> 
 
<dt>currency</dt> 
 
<dt>last</dt> 
 
<dt>close</dt> 
 
<dt>high</dt> 
 
<dt>low</dt> 
 
<dt>open</dt> 
 
<dt>volume</dt> 
 
<dt>isodate</dt> 
 
<dt>date</dt> 

</dl> <h2>Terms &amp; Conditions</h2>
<p>Use of www.athexgroup.gr is governed by any terms &amp; conditions of that site.</p>
<p>Finance::Quote is released under the GNU General Public License, version 2, which explicitly carries a &quot;No Warranty&quot; clause.</p>
