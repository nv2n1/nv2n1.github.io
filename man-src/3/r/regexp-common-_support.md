---
title: "Regexp::Common::_support(3)"
name: "regexp-common-_support"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-_support/"
description: "Regexp::Common::support – Support functions for Regexp::Common."
---

<p>Regexp::Common::support -- Support functions for Regexp::Common.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common::_support qw /luhn/;
    luhn ($number)    # Returns true/false.</code></pre><h2>DESCRIPTION</h2>
<p>This module contains some subroutines to be used by other &quot;Regexp::Common&quot; modules. It's not intended to be used directly. Subroutines from the module may disappear without any notice, or their meaning or interface may change without notice.</p>
<dl> 
<dt>luhn</dt> 
<dd>This subroutine returns true if its argument passes the luhn checksum test.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://www.webopedia.com/TERM/L/Luhn_formula.html&gt;.</p> <h2>AUTHOR</h2>
<p>Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
