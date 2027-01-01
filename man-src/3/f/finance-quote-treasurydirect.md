---
title: "Finance::Quote::TreasuryDirect(3)"
name: "finance-quote-treasurydirect"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-treasurydirect/"
description: "Finance::Quote::TreasuryDirect – Obtain bond quotes from Treasury Direct"
---

<p>Finance::Quote::TreasuryDirect – Obtain bond quotes from Treasury Direct</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch('treasurydirect', '912810QT8');</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains individual bond quotes by CUSIP number from treasurydirect.gov</p> <h2>LABELS RETURNED</h2>
<p>Information available from Treasury Direct may include the following labels:</p>
<p>method source symbol rate bid ask price date isodate</p> <h2>SEE ALSO</h2>
<p>treasurydirect.gov</p>
<p>Finance::Quote</p>
