---
title: "Finance::Quote::USBonds(3)"
name: "finance-quote-usbonds"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-usbonds/"
description: "Finance::Quote::USBonds – Obtain quotes for US Federal Bonds in the E, EE, or I series from the Treasury Direct website, http://www.treasurydirect.gov."
---

<p>Finance::Quote::USBonds – Obtain quotes for US Federal Bonds in the E, EE, or I series from the Treasury Direct website, http://www.treasurydirect.gov.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote ;
    $q = Finance::Quote-&gt;new ;
    %quote = $q-&gt;fetch ( "usbonds", "\EE-100-1993-10" ) ;</code></pre><h2>DESCRIPTION</h2>
<p>Module obtains quote information from the Treasury Direct website, www.treasurydirect.gov. Given a bond symbol, obtains the current prices for it.</p>
<p>The symbol nomenclature is as follows:</p>
<p>SS-DDDDD-YYYY-MM</p>
<p>Where <br/> SS = series (EE, E, or I) <br/> DDDDD = denomination <br/> YYYY = year issued <br/> MM = month issued</p>
<p>For example, 'EE-500-1988-02'</p>
<p>The symbols supplied are checked for format and validity. For example, bonds were only issued after 1942, only the specific denominations issued for EE bonds are allowed, etc.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::USBonds: exchange method source symbol currency date isodate version price</p> <h2>SEE ALSO</h2>
<p>Treasury bond value web interface - http://www.treasurydirect.gov/BC/SBCPrice</p>
<p>Finance::Quote</p> <h2>AUTHOR</h2>
<p>Kenneth J. Farley</p>
