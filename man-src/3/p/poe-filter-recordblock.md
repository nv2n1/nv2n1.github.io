---
title: "POE::Filter::RecordBlock(3)"
name: "poe-filter-recordblock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-recordblock/"
description: "POE::Filter::RecordBlock – translate between discrete records and blocks of them"
---

<p>POE::Filter::RecordBlock – translate between discrete records and blocks of them</p> <h2>SYNOPSIS</h2>
<p>Hello, dear reader. This SYNOPSIS does not contain a fully functioning sample program because your humble documenter cannot come up with a short, reasonable use case for this module. Please contact the maintainer if this module is useful to you. Otherwise you may wake up one morning to discover that it has been deprecated.</p><pre><code>  $filter = new POE::Filter::RecordBlock( BlockSize =&gt; 4 );
  $arrayref_of_arrayrefs = $filter-&gt;get($arrayref_of_raw_data);
  $arrayref_of_raw_chunks = $filter-&gt;put($arrayref_of_arrayrefs);
  $arrayref_of_raw_chunks = $filter-&gt;put($single_arrayref);
  $arrayref_of_leftovers = $filter-&gt;get_pending;
  $arrayref_of_leftovers = $filter-&gt;put_pending;</code></pre><h2>DESCRIPTION</h2>
<p>On input, POE::Filter::RecordBlock translates a stream of discrete items into a &quot;block&quot; of them. It does this by collecting items until it has BlockSize of them, then returning the lot of them in an array reference.</p>
<p>On output, this module flattens array references.</p>
<p>This module may be deprecated in the future. Please contact the maintainer if this module is useful to you.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>In addition to the usual POE::Filter methods, POE::Filter::RecordBlock supports the following.</p> <h3>new</h3>
<p><b>new()</b> takes at least one mandatory argument, BlockSize, which must be defined and greater than zero. <b>new()</b> also accepts a CheckPut Boolean parameter that indicates whether <b>put()</b> should check for the proper BlockSize before allowing data to be serialized.</p>
<p>Using CheckPut is not recommended, as it enables a write buffer in the filter, therefore breaking <b>put()</b> for normal use.</p> <h3>put_pending</h3>
<p><b>put_pending()</b> returns an arrayref of any records that are waiting to be sent. It is the outbound equivalent of POE::Filter's <b>get_pending()</b> accessor. <b>put_pending()</b> is not part of the canonical POE::Filter API, so nothing will use it. It's up to applications to handle pending output, whenever it's appropriate to do so.</p> <h3>blocksize</h3>
<p><b>blocksize()</b> is an accessor/mutator for POE::Filter::RecordBlock's BlockSize value.</p> <h3>checkput</h3>
<p><b>checkput()</b> is an accessor/mutator for POE::Filter::RecordBlock's CheckPut flag.</p> <h2>SEE ALSO</h2>
<p>POE::Filter for more information about filters in general.</p>
<p>POE::Filter::Stackable for more details on stacking filters.</p> <h2>BUGS</h2>
<p>This filter may maintain an output buffer that no other part of POE will know about.</p>
<p>This filter implements a highly specialized and seemingly not generally useful feature.</p>
<p>Does anyone use this filter? This filter may be deprecated if nobody speaks up.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The RecordBlock filter was contributed by Dieter Pearcey. Documentation is provided by Rocco Caputo.</p>
<p>Please see the POE manpage for more information about authors and contributors.</p>
