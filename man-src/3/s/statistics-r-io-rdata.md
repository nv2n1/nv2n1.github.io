---
title: "Statistics::R::IO::RData(3)"
name: "statistics-r-io-rdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-rdata/"
description: "Statistics::R::IO::RData – Supply object methods for RData files"
---

<p>Statistics::R::IO::RData – Supply object methods for RData files</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::RData;
    
    my $rdata = Statistics::R::IO::RData-&gt;new('.RData');
    my %r_workspace = $rdata-&gt;read;
    while (my ($var_name, $value) = each %r_workspace) {
        print $var_name, $value;
    }
    $rdata-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Statistics::R::IO::RData&quot; provides an object-oriented interface to parsing RData files. RData files store a serialization of a collection of <i>named</i> objects, typically a workspace. These files are created in R using the &quot;save&quot; function and are typically named with the &quot;.RData&quot; file extension. (Contents of the R workspace can also be saved automatically on exit to the file named <i>.RData</i>, which is by default automatically read in on startup.)</p> <h2>METHODS</h2>
<p>&quot;Statistics::R::IO::RData&quot; inherits from Statistics::R::IO::Base and provides an implementation for the &quot;read&quot; method that parses RData files.</p>
<dl> 
<dt>read</dt> 
<dd>Reads a contents of the filehandle and returns a hash whose keys are the names of objects stored in the file with corresponding values as Statistics::R::REXP instances.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
