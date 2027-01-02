---
title: "Statistics::R::REXP::List(3)"
name: "statistics-r-rexp-list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-list/"
description: "Statistics::R::REXP::List – an R generic vector (list)"
---

<p>Statistics::R::REXP::List – an R generic vector (list)</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::List
    
    my $vec = Statistics::R::REXP::List-&gt;new([
        1, '', 'foo', ['x', 22]
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R list, also called a generic vector (&quot;VECSXP&quot;). List elements can themselves be lists, and so can form a tree structure.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:List&quot; inherits from Statistics::R::REXP::Vector, with no added restrictions on the value of its elements. Missing values (&quot;NA&quot; in R) have value &quot;undef&quot;.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of generic vectors is &quot;VECSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of the list is an array reference to the Perl values of its &quot;elements&quot;, but using a scalar value to represent elements that are atomic vectors of length 1, rather than a one-element array reference. <p>The idea is that in R, &quot;1:3&quot;, and &quot;list(1, 2, 3)&quot; can often be used interchangeably, even though the list is really composed of three integer vectors, each of length one. Now, both will have native Perl representation of &quot;[1, 2, 3]&quot;.</p> <p>This only applies to elements that are atomic vectors. An element of type list will always be represented as an array reference:</p> <p>&quot;list(list(1), list(2), <a href="/docs/linux/man/3-list/">list</a>(3))-&gt;to_pl&quot; -&gt; &quot;[ [ 1 ], [ 2 ], [ 3 ] ]&quot;</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
