---
title: "Statistics::R::REXP::Logical(3)"
name: "statistics-r-rexp-logical"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-logical/"
description: "Statistics::R::REXP::Logical – an R logical vector"
---

<p>Statistics::R::REXP::Logical – an R logical vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Logical
    
    my $vec = Statistics::R::REXP::Logical-&gt;new([
        1, '', 'foo', undef
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R logical vector (&quot;LGLSXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Logical&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its elements are boolean (true/false) values. Elements have value 1 or 0, corresponding to &quot;TRUE&quot; and &quot;FALSE&quot;, respectively, while missing values (&quot;NA&quot; in R) have value &quot;undef&quot;.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of logical vectors is &quot;LGLSXP&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
