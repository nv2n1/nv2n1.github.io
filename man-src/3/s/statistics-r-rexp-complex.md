---
title: "Statistics::R::REXP::Complex(3)"
name: "statistics-r-rexp-complex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-complex/"
description: "Statistics::R::REXP::Complex – an R numeric vector"
---

<p>Statistics::R::REXP::Complex – an R numeric vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Complex;
    use Math::Complex ();
    
    my $vec = Statistics::R::REXP::Complex-&gt;new([
        1, cplx(4, 2), 'foo', 42
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R complex vector (&quot;CPLXSXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Complex&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its elements are complex numbers. Elements that are not numbers have value &quot;undef&quot;, as do elements with R value &quot;NA&quot;.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of complex vectors is &quot;CPLXSXP&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
