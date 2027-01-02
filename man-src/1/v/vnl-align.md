---
title: "vnl-align(1)"
name: "vnl-align"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-align/"
description: "vnl-align – aligns vnlog columns for easy interpretation by humans"
---

<p>vnl-align – aligns vnlog columns for easy interpretation by humans</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat tst.vnl
 # w x y z
 -10 40 asdf -
 -20 50 - 0.300000
 -30 10 whoa 0.500000
 $ vnl-align tst.vnl
 # w  x   y      z
 -10 40 asdf -
 -20 50 -    0.300000
 -30 10 whoa 0.500000</code></pre><h2>DESCRIPTION</h2>
<p>The basic usage is</p>

<pre> vnl-align logfile
</pre>
<p>The arguments are assumed to be the vnlog files. If no arguments are given, the input comes from STDIN.</p>
<p>This is very similar to &quot;column -t&quot;, but handles &quot;#&quot; lines properly:</p>
<p>1. The first &quot;#&quot; line is the legend. For the purposes of alignment, the leading <br/> &quot;#&quot; character and the first column label are treated as one column</p>
<p>2. All other &quot;#&quot; lines are output verbatim.</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 California Institute of Technology. Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
