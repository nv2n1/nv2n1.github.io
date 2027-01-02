---
title: "Statistics::R::REXP::Null(3)"
name: "statistics-r-rexp-null"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-null/"
description: "Statistics::R::REXP::Null – the R null object"
---

<p>Statistics::R::REXP::Null – the R null object</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP;
    
    my $null = Statistics::R::REXP::Null-&gt;new();
    say $rexp-&gt;is_null;
    print $rexp-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents the null R object (&quot;NILSXP&quot;). The null object does not have a value or attributes, and trying to set them will cause an exception.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::Null&quot; inherits from Statistics::R::REXP and adds no methods of its own.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of null objects is &quot;NILSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>The Perl value of &quot;NULL&quot; is &quot;undef&quot;.</dd> 
<dt>attributes</dt> 
<dd>Null objects have no attributes, so the attributes accessor always returns &quot;undef&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
