---
title: "Vnlog::Parser(3)"
name: "vnlog-parser"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vnlog-parser/"
description: "Vnlog::Parser – Simple library to parse vnlog data"
---

<p>Vnlog::Parser – Simple library to parse vnlog data</p> <h2>SYNOPSIS</h2>
<pre><code> use Vnlog::Parser;
 my $parser = Vnlog::Parser-&gt;new();
 while (&lt;DATA&gt;)
 {
     if( !$parser-&gt;parse($_) )
     {
         die "Error parsing vnlog line '$_': " . $parser-&gt;error();
     }
     my $d = $parser-&gt;getValuesHash();
     next unless %$d;
     say "$d-&gt;{time}: $d-&gt;{height}";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple perl script to parse vnlog input and make the incoming key/values available. The example above is representative of normal use. API functions are</p>
<ul> <li><b>new()</b> <p>Creates new Vnlog::Parser object. Takes no arguments.</p> </li> <li>parse(line) <p>Method to call for each input line. On error, a false value is returned.</p> </li> <li><b>error()</b> <p>If an error occurred, returns a string that describes the error.</p> </li> <li><b>getKeys()</b> <p>Returns a list-ref containing the current column labels or undef if this hasn't been parsed yet.</p> </li> <li><b>getValues()</b> <p>Returns a list-ref containing the values for the current line or undef if there aren't any. This isn't an error necessarily because this line could have been a comment. Empty fields are '-' in the vnlog and undef in the values returned here.</p> </li> <li><b>getValuesHash()</b> <p>Returns a hash-ref containing the key-value mapping for the current line or undef if there's no data in this line. This isn't an error necessarily because this line could have been a comment. Empty fields are '-' in the vnlog and undef in the values returned here.</p> </li> <li>  </li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/dkogan/vnlog&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 California Institute of Technology.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
