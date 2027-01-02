---
title: "Statistics::R::REXP::Unknown(3)"
name: "statistics-r-rexp-unknown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-unknown/"
description: "Statistics::R::REXP::Unknown – R object not representable in Rserve"
---

<p>Statistics::R::REXP::Unknown – R object not representable in Rserve</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Unknown;
    
    my $unknown = Statistics::R::REXP::Unknown-&gt;new(4);
    say $unknown-&gt;sexptype;
    say $unknown-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R object that's currently not representable by the Rserve protocol.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::Unknown&quot; inherits from Statistics::R::REXP and adds no methods of its own.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>sexptype</dt> 
<dd>The R SEXPTYPE &lt;http://cran.r-project.org/doc/manuals/r-release/R-ints.html#SEXPTYPEs&gt; of the object.</dd> 
<dt>to_pl</dt> 
<dd>The Perl value of the unknown type is &quot;undef&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
