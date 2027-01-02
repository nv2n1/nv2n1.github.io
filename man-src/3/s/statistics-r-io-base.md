---
title: "Statistics::R::IO::Base(3)"
name: "statistics-r-io-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-base/"
description: "Statistics::R::IO::Base – Common object methods for processing R files"
---

<p>Statistics::R::IO::Base – Common object methods for processing R files</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::Base;
    
    # $f is an instance of Base
    $f-&gt;does('Statistics::R::IO::Base');
    my $var = $rds-&gt;read;
    $f-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents a handle to an R-related file. This class cannot be directly instantiated (it will die if you call &quot;new&quot; on it), because it is intended as a base abstract class with concrete subclasses to parse specific types of files, such as RDS or RData.</p> <h2>METHODS</h2> <h3>CONSTRUCTOR</h3>
<dl> 
<dt>new $filename</dt> 
<dd>The single-argument constructor can be invoked with a scalar containing the name of the R file. This file will be immediately opened for reading using IO::File. The method will raise an exception if the file is not readable.</dd> 
<dt>new ATTRIBUTE_HASH_OR_HASH_REF</dt> 
<dd>The constructor's arguments can also be given as a hash or hash reference, specifying values of the object attributes (in this case, 'fh', for which any subclass of IO::Handle can be used).</dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>fh</dt> 
<dd>A file handle (stored as a reference to the IO::Handle) to the data being parsed.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>read</dt> 
<dd>Reads the contents of the filehandle and returns a Statistics::R::REXP.</dd> 
<dt>close</dt> 
<dd>Closes the object's filehandle. This method is automatically invoked when the object is destroyed.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Instances of this class are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
