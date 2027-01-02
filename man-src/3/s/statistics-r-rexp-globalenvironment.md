---
title: "Statistics::R::REXP::GlobalEnvironment(3)"
name: "statistics-r-rexp-globalenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-globalenvironment/"
description: "Statistics::R::REXP::GlobalEnvironment – the global R environment (\".GlobalEnv\")"
---

<p>Statistics::R::REXP::GlobalEnvironment – the global R environment (&quot;.GlobalEnv&quot;)</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::GlobalEnvironment
    
    my $env = Statistics::R::REXP::GlobalEnvironment-&gt;new([
        x =&gt; Statistics::R::REXP::Character-&gt;new(['foo', 'bar']),
        b =&gt; Statistics::R::REXP::Double-&gt;new([1, 2, 3]),
    ]);
    print $env-&gt;elements;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an R environment (&quot;ENVSXP&quot;), more often known as the user's workspace. An assignment operation from the command line will cause the relevant object to be placed in this environment.</p>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of &quot;.GlobalEnv&quot; by the &quot;IO&quot; classes.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP:GlobalEnvironment&quot; inherits from Statistics::R::REXP::Environment, with the added restriction that it doesn't have attributes or enclosure. Trying to create a GlobalEnvironment instance that doesn't follow this restriction will raise an exception.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>name</dt> 
<dd>Just as in R, the name of the GlobalEnvironment is &quot;R_GlobalEnvironment&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
