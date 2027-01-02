---
title: "Statistics::R::REXP::Integer(3)"
name: "statistics-r-rexp-integer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-integer/"
description: "Statistics::R::REXP::Integer – an R integer vector"
---

<p>Statistics::R::REXP::Integer – an R integer vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Integer
    
    my $vec = Statistics::R::REXP::Integer-&gt;new([
        1, 4, 'foo', 42
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R integer vector (&quot;INTSXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Integer&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its elements are truncated to integer values. Elements that are not numbers have value &quot;undef&quot;, as do elements with R value &quot;NA&quot;.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of integer vectors is &quot;INTSXP&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
