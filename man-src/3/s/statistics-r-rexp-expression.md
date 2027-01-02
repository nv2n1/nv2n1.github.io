---
title: "Statistics::R::REXP::Expression(3)"
name: "statistics-r-rexp-expression"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-expression/"
description: "Statistics::R::REXP::Expression – an R expression vector"
---

<p>Statistics::R::REXP::Expression – an R expression vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Expression
    
    # Representation of the R call C&lt;expresson(1 + 2))&gt;:
    my $vec = Statistics::R::REXP::Expression-&gt;new([
        Statistics::R::REXP::Language-&gt;new([
            Statistics::R::REXP::Symbol-&gt;new('+'),
            Statistics::R::REXP::Double-&gt;new([1]),
            Statistics::R::REXP::Double-&gt;new([2])
    ])]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R expression vectors (&quot;EXPRSXP&quot;). These objects represent a list of calls, symbols, etc., for example as returned by calling R function &quot;parse&quot; or &quot;expression&quot;.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Expression&quot; inherits from Statistics::R::REXP::List, with no added restrictions on the value of its elements.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of expressions is &quot;EXPRSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of the expression vector is an array reference to the Perl values of its &quot;elements&quot;. (That is, it's equivalent to &quot;map {$_-&quot;to_pl}, $vec-&gt;elements&gt;.) Unlike List, elements that are atomic vectors of length 1 are still represented as a one-element array reference, rather than scalar values.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
