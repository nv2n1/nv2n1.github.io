---
title: "Statistics::R::IO::RDS(3)"
name: "statistics-r-io-rds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-rds/"
description: "Statistics::R::IO::RDS – Supply object methods for RDS files"
---

<p>Statistics::R::IO::RDS – Supply object methods for RDS files</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::RDS;
    
    my $rds = Statistics::R::IO::RDS-&gt;new('file.rds');
    my $var = $rds-&gt;read;
    print $var-&gt;to_pl;
    $rds-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Statistics::R::IO::RDS&quot; provides an object-oriented interface to parsing RDS files. RDS files store a serialization of a single R object (and, if the object contains references to other objects, such as environments, all the referenced objects as well). These files are created in R using the &quot;readRDS&quot; function and are typically named with the &quot;.rds&quot; file extension.</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::IO::RDS&quot; inherits from Statistics::R::IO::Base and provides an implementation for the &quot;read&quot; method that parses RDS files.</p>
<dl> 
<dt>read</dt> 
<dd>Reads the contents of the filehandle and returns a Statistics::R::REXP.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Instances of this class are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
