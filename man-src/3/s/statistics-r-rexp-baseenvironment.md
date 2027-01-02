---
title: "Statistics::R::REXP::BaseEnvironment(3)"
name: "statistics-r-rexp-baseenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-rexp-baseenvironment/"
description: "Statistics::R::REXP::BaseEnvironment – the base R environment (\"baseenv()\")"
---

<p>Statistics::R::REXP::BaseEnvironment – the base R environment (&quot;baseenv()&quot;)</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::REXP::BaseEnvironment
    
    my $env = Statistics::R::REXP::BaseEnvironment-&gt;new;
    print $env-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents a special R environment (&quot;ENVSXP&quot;) that is the environment of the base package itself.</p>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of &quot;baseenv()&quot; by the &quot;IO&quot; classes.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::REXP::BaseEnvironment&quot; inherits from Statistics::R::REXP::Environment, with the added restriction that it doesn't have attributes, enclosure, or any contents. Trying to create an BaseEnvironment instance that doesn't follow this restriction will raise an exception.</p> <h3>ACCESSORS</h3>
<dl> 
<dt>name</dt> 
<dd>Just as in R, the name of the BaseEnvironment is &quot;R_BaseEnv&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Classes in the &quot;REXP&quot; hierarchy are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
