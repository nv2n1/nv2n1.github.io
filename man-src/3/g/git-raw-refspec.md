---
title: "Git::Raw::RefSpec(3)"
name: "git-raw-refspec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-refspec/"
description: "Git::Raw::RefSpec – Git refspec class"
---

<p>Git::Raw::RefSpec – Git refspec class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::RefSpec represents a Git refspec.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>parse( $input, $is_fetch )</h3>
<p>Parse the refspec string $input.</p> <h3>dst( )</h3>
<p>Retrieve the destination specifier of the refspec.</p> <h3>dst_matches( $name )</h3>
<p>Check if the refspec's destination descriptor matches the reference named by $name.</p> <h3>src( )</h3>
<p>Retrieve the source specifier of the refspec.</p> <h3>src_matches( $name )</h3>
<p>Check if the refspec's source descriptor matches the reference named by $name.</p> <h3>string( )</h3>
<p>Get the refspec's string.</p> <h3>direction( )</h3>
<p>Get the refspec's direction. It is either &quot;fetch&quot; or &quot;push&quot;.</p> <h3>transform( $name )</h3>
<p>Transform $name to its target following the refspec's rules.</p> <h3>rtransform( $name )</h3>
<p>Transform the target reference $name to its source reference name following the refspec's rules.</p> <h3>is_force( )</h3>
<p>Get the refspec's force update setting.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
