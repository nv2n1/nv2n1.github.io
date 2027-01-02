---
title: "Statistics::R::REXP::Language(3)"
name: "statistics-r-rexp-language"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-language/"
description: "Statistics::R::REXP::Language – an R language vector"
---

<p>Statistics::R::REXP::Language – an R language vector</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Language
    
    # Representation of the R call C&lt;mean(c(1, 2, 3))&gt;:
    my $vec = Statistics::R::REXP::Language-&gt;new([
        Statistics::R::REXP::Symbol-&gt;new('mean'),
        Statistics::R::REXP::Double-&gt;new([1, 2, 3])
    ]);
    print $vec-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R language vector (&quot;LANGSXP&quot;). These objects represent calls (such as model formulae), with first element a reference to the function being called, and the remainder the actual arguments of the call. Names of arguments, if given, are recorded in the 'names' attribute (itself as Statistics::R::REXP::Character vector), with unnamed arguments having name ''. If no arguments were named, the language objects will not have a defined 'names' attribute.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Language&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its first element has to be a Statistics::R::REXP::Symbol or another &quot;Language&quot; instance. Trying to create a Language instance that doesn't follow this restriction will raise an exception.</p>
<dl> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of language vectors is &quot;LANGSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of the language vector is an array reference to the Perl values of its &quot;elements&quot;. (That is, it's equivalent to &quot;map {$_-&quot;to_pl}, $vec-&gt;elements&gt;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
