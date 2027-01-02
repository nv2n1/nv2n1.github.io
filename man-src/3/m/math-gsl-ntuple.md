---
title: "Math::GSL::NTuple(3)"
name: "math-gsl-ntuple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-ntuple/"
description: "Math::GSL::NTuple – Functions for creating and manipulating ntuples, sets of values"
---

<p>Math::GSL::NTuple – Functions for creating and manipulating ntuples, sets of values</p> <h2>SYNOPSIS</h2>
<p>This module is partially implemented. Patches Welcome!</p><pre><code>    use Math::GSL::NTuple qw /:all/;</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions in this module :</p>
<ul> <li>&lt;gsl_ntuple_open($filename, $ntuple_data, $size)&gt; <p>This function opens an existing ntuple file $filename for reading and returns a pointer to a corresponding ntuple struct. The ntuples in the file must have size $size. A pointer to memory for the current ntuple row $ntuple_data, which is an array reference, must be supplied -- this is used to copy ntuples in and out of the file.</p> </li> <li>&lt;gsl_ntuple_create&gt; <p>This function creates a new write-only ntuple file $filename for ntuples of size $size and returns a pointer to the newly created ntuple struct. Any existing file with the same name is truncated to zero length and overwritten. A pointer to memory for the current ntuple row $ntuple_data, which is an array reference, must be supplied -- this is used to copy ntuples in and out of the file.</p> </li> <li>&lt;gsl_ntuple_write($ntuple)&gt; <p>This function writes the current $ntuple $ntuple-&gt;{ntuple_data} of size $ntuple-&gt;{size} to the corresponding file.</p> </li> <li>&lt;gsl_ntuple_bookdata($ntuple)&gt; <p>This function is a synonym for gsl_ntuple_write.</p> </li> <li>&lt;gsl_ntuple_read($ntuple)&gt; <p>This function reads the current row of the ntuple file for ntuple and stores the values in $ntuple-&gt;{data}.</p> </li> <li>&lt;<b>gsl_ntuple_project()</b>&gt;</li> <li>&lt;gsl_ntuple_close($ntuple)&gt; <p>This function closes the ntuple file ntuple and frees its associated allocated memory.</p> </li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
