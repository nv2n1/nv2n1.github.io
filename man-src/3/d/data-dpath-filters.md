---
title: "Data::DPath::Filters(3)"
name: "data-dpath-filters"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dpath-filters/"
description: "Data::DPath::Filters – Magic functions available inside filter conditions"
---

<p>Data::DPath::Filters – Magic functions available inside filter conditions</p> <h2>API METHODS</h2> <h3>affe</h3>
<p>Mysterious test function. Will vanish. Soon. Or will it really? No, probably not. I like it. :-)</p>
<p>Returns true if the value eq &quot;affe&quot;.</p> <h3>idx</h3>
<p>Returns the current index inside array elements.</p>
<p>Please note that the current matching elements might not be in a defined order if resulting from anything else than arrays.</p> <h3>size</h3>
<p>Returns the size of the current element. If it is an array ref it returns the number of elements, if it is a hash ref it returns number of keys, if it is a scalar it returns 1, everything else returns -1.</p> <h3>key</h3>
<p>If it is a hashref returns the key under which the current element is associated as value. Else it returns undef.</p>
<p>This gives the <b>key()</b> function kind of a &quot;look back&quot; behaviour because the associated point is already after that key.</p> <h3>value</h3>
<p>Returns the value of the current element.</p> <h3>isa</h3>
<p>Frontend to UNIVERSAL::isa. True if the current element is_a given class.</p> <h3>reftype</h3>
<p>Frontend to Scalar::Util::reftype.</p>
<p>Returns Scalar::Util::reftype of current element $_. With this you can do comparison by yourself with &quot;eq&quot;, &quot;=~&quot;, &quot;~~&quot; or whatever in filter expressions.</p> <h3>is_reftype($EXPECTED_TYPE)</h3>
<p>Frontend to Scalar::Util::reftype.</p>
<p>Checks whether Scalar::Util::reftype of current element $_ equals the provided argument $EXPECTED_TYPE and returns true/false.</p> <h2>AUTHOR</h2>
<p>Steffen Schwigon &lt;ss5@renormalist.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Steffen Schwigon.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
