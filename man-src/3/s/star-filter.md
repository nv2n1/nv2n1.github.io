---
title: "STAR::Filter(3)"
name: "star-filter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-star-filter/"
description: "STAR::Filter – Perl extension for filtering DataBlock objects"
---

<p>STAR::Filter – Perl extension for filtering DataBlock objects</p> <h3>Version</h3>
<p>This documentation refers to version 0.01 of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use STAR::Filter;</code></pre><h2>DESCRIPTION</h2>
<p>Contains the filter object for filtering DataBlock objects. DataBlock objects are created by Parser and modified by DataBlock.</p> <h2>CLASS METHODS</h2> <h3>filter_dict</h3>
<pre>  Usage:  $filtered_dict = STAR::Filter-&gt;filter_dict(
                             -dict=&gt;$dict,
                             -options=&gt;$options);
</pre>
<p>A (very simplistic) interactive method for filtering a STAR::Dictionary object (.cob file). The user is prompted for each category whether to include (retain) it in the filtered object. The method returns a reference to the filtered (reduced) STAR::Dictionary object.</p>
<p>Note: This method is preliminary and subject to change.</p> <h3>filter_through_dict</h3>
<pre>  Usage:  $filtered_data = STAR::Filter-&gt;filter_through_dict(
                             -data=&gt;$data,
                             -dict=&gt;$dict,
                             -options=&gt;$options);
</pre>
<p>Filters an STAR::DataBlock object through a STAR::Dictionary object. Returns a reference to a new STAR::DataBlock object in which only those items are included which were defined in the specified dictionary.</p> <h2>AUTHOR</h2>
<p>Wolfgang Bluhm, mail@wbluhm.com</p> <h3>Acknowledgments</h3>
<p>Thanks to Phil Bourne, Helge Weissig, Anne Kuller, Doug Greer, Michele Bluhm, and others for support, help, and comments.</p> <h2>COPYRIGHT</h2>
<p>A full copyright statement is provided with the distribution Copyright (c) 2000 University of California, San Diego</p> <h2>SEE ALSO</h2>
<p>STAR::Parser, STAR::DataBlock, STAR::Dictionary.</p>
