---
title: "Statistics::R::REXP::Double(3)"
name: "statistics-r-rexp-double"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-double/"
description: "Statistics::R::REXP::Double – an R numeric vector"
---

<p>Statistics::R::REXP::Double – an R numeric vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Double
    
    my $vec = Statistics::R::REXP::Double-&gt;new([
        1, 4, 'foo', 42
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R numeric (aka double) vector (&quot;REALSXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Double&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its elements are real numbers. Elements that are not numbers have value &quot;undef&quot;, as do elements with R value &quot;NA&quot;.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of complex vectors is &quot;REALSXP&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
