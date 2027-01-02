---
title: "Statistics::R::REXP::S4(3)"
name: "statistics-r-rexp-s4"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-s4/"
description: "Statistics::R::REXP::S4 – an R closure"
---

<p>Statistics::R::REXP::S4 – an R closure</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::S4;
    
    my $s4 = Statistics::R::REXP::S4-&gt;new(class =&gt; ['some name'], package = '.GlobalEnv');
    print $s4-&gt;class;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R S4 object (&quot;S4SXP&quot;).</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::S4&quot; inherits from Statistics::R::REXP.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>class</dt> 
<dd>Name of the object's class.</dd> 
<dt>package</dt> 
<dd>Name of the package in which the object's class is defined (or &quot;.GlobalEnv&quot; if it's defined in the global environment).</dd> 
<dt>slots</dt> 
<dd>A hash reference to the object's slots.</dd> 
<dt>sexptype</dt> 
<dd>SEXPTYPE of symbols is &quot;S4SXP&quot;.</dd> 
<dt>to_pl</dt> 
<dd>Perl value of an S4 instance is a hash with elements &quot;class&quot;, &quot;slots&quot;, and &quot;package&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
