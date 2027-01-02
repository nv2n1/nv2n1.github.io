---
title: "Statistics::R::REXP::Vector(3)"
name: "statistics-r-rexp-vector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-vector/"
description: "Statistics::R::REXP::Vector – an R vector"
---

<p>Statistics::R::REXP::Vector – an R vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Vector;
    
    # $vec is an instance of Vector
    $vec-&gt;does('Statistics::R::REXP::Vector');
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R vector. This class cannot be directly instantiated (it will die if you call &quot;new&quot; on it), because it is intended as a base abstract class with concrete subclasses to represent specific types of vectors, such as numeric or list.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::Vector&quot; inherits from Statistics::R::REXP.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>elements</dt> 
<dd>Returns an array reference to the vector's elements.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of the language vector is an array reference to the Perl values of its &quot;elements&quot;. (That is, it's equivalent to &quot;map {$_-&quot;to_pl}, $vec-&gt;elements&gt;.)</dd> 
<dt>type</dt> 
<dd>Human-friendly description of the vector type (e.g., &quot;double&quot; vs. &quot;list&quot;). For the true R type, use sexptype.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
