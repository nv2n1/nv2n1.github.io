---
title: "Data::DPath::Context(3)"
name: "data-dpath-context"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dpath-context/"
description: "Data::DPath::Context – Abstraction for a current context that enables incremental searches"
---

<p>Data::DPath::Context – Abstraction for a current context that enables incremental searches</p> <h2>API METHODS</h2> <h3>new ( %args )</h3>
<p>Constructor; creates instance.</p>
<p>Args:</p>
<dl> 
<dt>give_references</dt> 
<dd>Default 0. If set to true value then results are references to the matched points in the data structure.</dd>
</dl> <h3>match( $dpath )</h3>
<p>Return array of all data that match the given DPath.</p> <h3>matchr( $dpath )</h3>
<p>Return array ref of all data that match the given DPath.</p> <h3>isearch( $path_str )</h3>
<p>Searches a path relative to current context and returns an iterator. See Iterator style for usage.</p> <h3><b>ref()</b></h3>
<p>It returns the reference to the actual data from the current context's first element. This mostly makes sense on contexts returned by iterators as there is only one point there.</p>
<p>(Having the reference theoretically allows you to even change the data on this point. It's not yet clear what impact this has to currently active iterators, which <b>should</b> still return the original data but that's not yet tested. So don't rely on that behaviour.)</p> <h3><b>deref()</b></h3>
<p>This is one dereference step on top of <b><i>ref()</i></b><i></i>. It gives you the actual data found. Most of the time you want this.</p> <h3>first_point</h3>
<p>On a current context consisting on a set of points it returns the first point. This makes most sense with Iterator style API when the current iterator contains exactly one point.</p> <h3>all_points</h3>
<p>On a current context consisting on a set of points it returns all those. This method is a functional complement to <i>first_point</i>.</p> <h2>UTILITY SUBS/METHODS</h2> <h3>_all</h3>
<p>Returns all values covered by current context.</p>
<p>If &quot;give_references&quot; is set to true value then results are references to the matched points in the data structure.</p> <h3>_search( $dpath )</h3>
<p>Return new context for a DPath relative to current context.</p> <h3>_filter_points</h3>
<p>Evaluates the filter condition in brackets. It differenciates between simple integers, which are taken as array index, and all other conditions, which are taken as evaled perl expression in a grep like expression onto the set of points found by current step.</p> <h3>current_points</h3>
<p>Attribute / accessor.</p> <h3>give_references</h3>
<p>Attribute / accessor.</p> <h2>aliased classes</h2>
<p>That's just to make Pod::Coverage happy which does not handle aliased modules.</p> <h3>Context</h3> <h3>Point</h3> <h3>Step</h3> <h2>AUTHOR</h2>
<p>Steffen Schwigon &lt;ss5@renormalist.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Steffen Schwigon.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
