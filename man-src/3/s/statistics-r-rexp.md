---
title: "Statistics::R::REXP(3)"
name: "statistics-r-rexp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp/"
description: "Statistics::R::REXP – base class for R objects (\"SEXP\"s)"
---

<p>Statistics::R::REXP – base class for R objects (&quot;SEXP&quot;s)</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP;
    
    # we usually get REXPs from an RDS file:
    my $rexp = Statistics::R::IO::readRDS('file.rds');
    
    # REXPs are stringifiable
    say $rexp;
    
    # REXPs can be converted to the closest native Perl data type
    print $rexp-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents a native R object. This class cannot be directly instantiated (it will die if you call &quot;new&quot; on it), because it is intended as a base abstract class with concrete subclasses to represent specific object types.</p>
<p>An R object has a value and an optional set of named attributes, which themselves are R objects. Because the meaning of 'value' depends on the actual object type (for example, a vector vs. a &quot;NULL&quot;, in R terminology), &quot;REXP&quot; does not provide a generic value accessor method, although individual subclasses will typically have one.</p> <h2>METHODS</h2>
<dl> 
<dt>attributes</dt> 
<dd>Returns a hash reference to the object's attributes.</dd> 
<dt>sexptype</dt> 
<dd>Returns the <i>name</i> of the corresponding R SEXP type, as listed in SEXPTYPE &lt;http://cran.r-project.org/doc/manuals/r-release/R-ints.html#SEXPTYPEs&gt;.</dd> 
<dt>to_pl</dt> 
<dd>Returns <i>Perl</i> representation of the object's value. This is an abstract method; see concrete subclasses for the value returned by specific object types, as well as the way to access the <i>R</i> (-ish) value of the object, if such makes sense.</dd> 
<dt>is_null</dt> 
<dd>Returns TRUE if the object is an R &quot;NULL&quot; object. In &quot;REXP&quot;'s class hierarchy, this is the case only for &quot;Statistics::REXP::Null&quot;.</dd> 
<dt>is_vector</dt> 
<dd>Returns TRUE if the object is an R vector object. In &quot;REXP&quot;'s class hierarchy, this is the case only for &quot;Statistics::REXP::Vector&quot; and its descendants.</dd> 
<dt>inherits CLASS_NAME</dt> 
<dd>Returns TRUE if the object is an instance of R S3-style class &quot;CLASS_NAME&quot;, in the same fashion as the R function &quot;base::inherits &lt;http://stat.ethz.ch/R-manual/R-patched/library/base/html/class.html&gt;&quot;.</dd>
</dl> <h2>OVERLOADS</h2>
<p>&quot;REXP&quot; overloads the stringification, &quot;eq&quot; and &quot;ne&quot; methods; subclasses further specialize for their types if necesssary.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>More &quot;is_*&quot; accessors should be added.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
