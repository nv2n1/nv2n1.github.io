---
title: "Regexp::Common::CC(3)"
name: "regexp-common-cc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-cc/"
description: "Regexp::Common::CC – provide patterns for credit card numbers."
---

<p>Regexp::Common::CC -- provide patterns for credit card numbers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /CC/;
    while (&lt;&gt;) {
        /^$RE{CC}{Mastercard}$/   and  print "Mastercard card number\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p>
<p>This module offers patterns for credit card numbers of several major credit card types. Currently, the supported cards are: <i>Mastercard</i>, <i>Amex</i>, <i>Diners Club</i>, and <i>Discover</i>.</p> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p>
<dl> 
<dt>&lt;http://www.freedom.nlachnet.com/~hstiles/cardtype.html&gt;</dt> 
<dd>Credit Card Validation - Check Digits</dd> 
<dt>&lt;http://euro.ecom.cmu.edu/resources/elibrary/everycc.htm&gt;</dt> 
<dd>Everything you ever wanted to know about CC's</dd> 
<dt>&lt;http://www.webopedia.com/TERM/L/Luhn_formula.html&gt;</dt> 
<dd>Luhn formula</dd>
</dl> <h2>AUTHORS</h2>
<p>Damian Conway (<i>damian@conway.org</i>) and Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
