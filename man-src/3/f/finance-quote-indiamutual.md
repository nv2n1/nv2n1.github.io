---
title: "Finance::Quote::IndiaMutual(3)"
name: "finance-quote-indiamutual"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-indiamutual/"
description: "Finance::Quote::IndiaMutual – Obtain Indian mutual fund prices from amfiindia.com"
---

<p>Finance::Quote::IndiaMutual – Obtain Indian mutual fund prices from amfiindia.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    # Can failover to other methods
    %stockinfo = $q-&gt;fetch("indiamutual", "amfiindia-code");
    # Use this module only
    %stockinfo = $q-&gt;fetch("amfiindia", "amfiindia-code");
    # NOTE: currently no failover methods exist for indiamutual</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains information about Indian Mutual Fund prices from the Association of Mutual Funds India website amfiindia.com. The information source &quot;indiamutual&quot; can be used if the source of prices is irrelevant, and &quot;amfiindia&quot; if you specifically want to use information downloaded from amfiindia.com.</p> <h2>AMFIINDIA-CODE/ISIN</h2>
<p>In India, not all funds have an ISIN. However, they do have a scheme code. You can use those if you can't find the ISIN. See AMFI site for details. http://www.amfiindia.com/nav-history-download</p> <h2>LABELS RETURNED</h2>
<p>Information available from amfiindia may include the following labels:</p>
<dl> 
<dt>method</dt> 
 
<dt>link</dt> 
 
<dt>source</dt> 
 
<dt>name</dt> 
 
<dt>currency</dt> 
 
<dt>nav</dt> 

</dl>
<p>The link label will be a url location for the NAV list table for all funds.</p> <h2>NOTES</h2>
<p>AMFI provides a link to download a text file containing all the NAVs &lt;https://www.amfiindia.com/spages/NAVAll.txt&gt;. It is processed in memory using the IO::String Perl module.</p> <h2>SEE ALSO</h2>
<p>AMFI india website - http://www.amfiindia.com/</p>
<p>Finance::Quote</p>
