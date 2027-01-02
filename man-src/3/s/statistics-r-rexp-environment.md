---
title: "Statistics::R::REXP::Environment(3)"
name: "statistics-r-rexp-environment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-environment/"
description: "Statistics::R::REXP::Environment – an R environment"
---

<p>Statistics::R::REXP::Environment – an R environment</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::Environment
    
    my $env = Statistics::R::REXP::Environment-&gt;new({
        x =&gt; Statistics::R::REXP::Character-&gt;new(['foo', 'bar']),
        b =&gt; Statistics::R::REXP::Double-&gt;new([1, 2, 3]),
    });
    print $env-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R environment (&quot;ENVSXP&quot;). Environments in R consist of a <i>frame</i>, a set of symbol-value pairs, and an <i>enclosure</i>, a pointer to an enclosing (also called &quot;parent&quot;) environment. Environments form a tree structure, with a special <i>emptyenv</i> environment at the root, which has no parent.</p>
<p>These objects represent calls (such as model formulae), with first element a reference to the function being called, and the remainder the actual arguments of the call. Names of arguments, if given, are recorded in the 'names' attribute (itself as Statistics::R::REXP::Character vector), with unnamed arguments having name ''. If no arguments were named, the environment objects will not have a defined 'names' attribute.</p>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of &quot;ENVSXP&quot;s by the &quot;IO&quot; classes.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:Environment&quot; inherits from Statistics::R::REXP::Vector, with the added restriction that its first element has to be a Statistics::R::REXP::Symbol or another &quot;Environment&quot; instance. Trying to create a Environment instance that doesn't follow this restriction will raise an exception.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>frame</dt> 
<dd>Returns a reference to the hash of symbol-value pairs representing the environment's frame, i.e., the variable with bound values in the environment.</dd> 
<dt>enclosure</dt> 
<dd>Returns a reference to the parent Environment, if it is defined.</dd> 
<dt>name</dt> 
<dd>Environments can be named, although this is not normally settable from R code. Typically, only the system environments (such as namespaces), and environments created by &quot;attach&quot;-ing an object, have a name.</dd> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of environments is &quot;ENVSXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Environments do not have a native Perl representation and trying to call this access will raise an exception.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
