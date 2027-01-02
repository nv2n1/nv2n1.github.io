---
title: "PDL::IO::HDF::VS(3)"
name: "pdl-io-hdf-vs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf-vs/"
description: "PDL::IO::HDF::VS – An interface library for HDF4 files."
---

<p>PDL::IO::HDF::VS – An interface library for HDF4 files.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL;
  use PDL::IO::HDF::VS;
   #### no doc for now ####</code></pre><h2>DESCRIPTION</h2>
<p>This library provides functions to manipulate HDF4 files with VS and V interface (reading, writing, ...)</p>
<p>For more information on HDF4, see http://www.hdfgroup.org/products/hdf4/</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<pre>    Open or create a new HDF object with VS and V interface.
</pre>

<pre>    Arguments:
        1 : The name of the HDF file.
            If you want to write to it, prepend the name with the '+' character : &quot;+name.hdf&quot;
            If you want to create it, prepend the name with the '-' character : &quot;-name.hdf&quot;
            Otherwise the file will be opened in read only mode.
    Returns the hdf object (die on error)
</pre>

<pre>    my $hdf = PDL::IO::HDF::VS-&gt;new(&quot;file.hdf&quot;);
</pre> <h3>close</h3>
<pre>    Close the VS interface.
</pre>

<pre>    no arguments
</pre>

<pre>    my $result = $hdf-&gt;close();
</pre> <h2>CURRENT AUTHOR &amp; MAINTAINER</h2>
<p>Judd Taylor, Orbital Systems, Ltd. judd dot t at orbitalsystems dot com</p> <h2>PREVIOUS AUTHORS</h2>
<p>Olivier Archer olivier.archer@ifremer.fr contribs of Patrick Leilde patrick.leilde@ifremer.fr</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), PDL, PDL::IO::HDF.</p>
