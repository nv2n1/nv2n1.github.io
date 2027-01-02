---
title: "Statistics::R::REXP::Symbol(3)"
name: "statistics-r-rexp-symbol"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-symbol/"
description: "Statistics::R::REXP::Symbol – an R symbol"
---

<p>Statistics::R::REXP::Symbol – an R symbol</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Symbol;
    
    my $sym = Statistics::R::REXP::Symbol-&gt;new('some name');
    print $sym-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R symbol/name object (&quot;SYMSXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::Symbol&quot; inherits from Statistics::R::REXP.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>name</dt> 
<dd>String value of the symbol.</dd> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of symbols is &quot;SYMSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of the symbol is just its &quot;name&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
