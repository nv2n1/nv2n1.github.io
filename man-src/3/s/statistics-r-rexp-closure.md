---
title: "Statistics::R::REXP::Closure(3)"
name: "statistics-r-rexp-closure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-closure/"
description: "Statistics::R::REXP::Closure – an R closure"
---

<p>Statistics::R::REXP::Closure – an R closure</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Closure
    
    my $clos = Statistics::R::REXP::Closure-&gt;new(body =&gt; {
        Statistics::R::REXP::Language-&gt;new([
            Statistics::R::REXP::Symbol-&gt;new('mean'),
            Statistics::R::REXP::Double-&gt;new([1, 2, 3])
    ])
    });
    print $env-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R closure (&quot;ENVSXP&quot;). Closures in R are constructed with &quot;function&quot; and consist of a arguments(<i>args</i>) -- optionally with default values (<i>defaults</i>); a <i>body</i>; and an <i>environment</i>, a pointer to an enclosing evaluation frame when the closure is used.</p>
<p>These objects represent calls (such as model formulae), with first element a reference to the function being called, and the remainder the actual arguments of the call. Names of arguments, if given, are recorded in the 'names' attribute (itself as Statistics::R::REXP::Character vector), with unnamed arguments having name ''. If no arguments were named, the environment objects will not have a defined 'names' attribute.</p>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of &quot;ENVSXP&quot;s by the &quot;IO&quot; classes.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Environment&quot; inherits from Statistics::R::REXP, with the added restriction that its first element has to be a Statistics::R::REXP::Symbol or another &quot;Environment&quot; instance. Trying to create a Closure instance that doesn't follow this restriction will raise an exception.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>args</dt> 
<dd>An reference to the array of argument names.</dd> 
<dt>defaults</dt> 
<dd>Returns an array reference to default values of corresponding arguments, or &quot;undef&quot;s if the argument does not have a default. (If none of the arguments have defaults, this can be an empty array.</dd> 
<dt>body</dt> 
<dd>Returns the Statistics::R::REXP representing the body of the function.</dd> 
<dt>environment</dt> 
<dd>Returns a reference to the enclosing evaluation frame, i.e., the environment within which the function is defined and looks up any free variables. This attribute is optional because some serialization mechanisms (notably Rserve's QAP), do not save the closure's environment.</dd> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of closures is &quot;CLOSSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Closures do not have a native Perl representation and trying to call this access will raise an exception.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
