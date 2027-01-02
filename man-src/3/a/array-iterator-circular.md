---
title: "Array::Iterator::Circular(3)"
name: "array-iterator-circular"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-iterator-circular/"
description: "Array::Iterator::Circular – This iterator will loop continuosly as long as \"next\" or \"get_next\" is called."
---

<h2>VERSION</h2>
<p>Version 0.136</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::Iterator::Circular;
  # create an instance with a
  # small array
  my $color_iterator = Array::Iterator::Circular-&gt;new(qw(red green blue orange));
  # this is a large list of
  # arbitrary items
  my @long_list_of_items = ( ... );
  # as we loop through the items ...
  foreach my $item (@long_list_of_items) {
      # we assign color from our color
      # iterator, which will keep dispensing
      # as it loops through its set
      $item-&gt;set_color($color_iterator-&gt;next());
  }
  # tell us how many times the set
  # was looped through
  print $color_iterator-&gt;get_loop_count();</code></pre><h2>DESCRIPTION</h2>
<p>This iterator will loop continuosly as long as &quot;next&quot; or &quot;get_next&quot; is called. The &quot;has_next&quot; method will always return true (1), since the list will always loop back. This is useful when you need a list to repeat itself, but don't want to (or care to) know that it is doing so.</p> <h2>METHODS</h2>
<p>This is a subclass of Array::Iterator, only those methods that have been added or altered are documented here, refer to the Array::Iterator documentation for more information.</p>
<dl> 
<dt><b>has_next</b></dt> 
<dd>Since we endlessly loop, this will always return true (1).</dd> 
<dt><b>next</b></dt> 
<dd>This will return the next item in the array, and when it reaches the end of the array, it will loop back to the beginning again.</dd> 
<dt><b>get_next</b></dt> 
<dd>This method is now defined in terms of &quot;next&quot;, since neither will even stop dispensing items, there is no need to differentiate.</dd> 
<dt><b>is_start</b></dt> 
<dd>If at anytime during your looping, you want to know if you have arrived back at the start of you list, you can ask this method.</dd> 
<dt><b>is_end</b></dt> 
<dd>If at anytime during your looping, you want to know if you have gotten to the end of you list, you can ask this method.</dd> 
<dt><b>get_loop_count</b></dt> 
<dd>This method will tell you how many times the iterator has looped back to its start.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This is a subclass of <b>Array::Iterator</b>, please refer to it for more documentation.</p> <h2>MAINTAINER</h2>
<p>Nigel Horne, &quot;&lt;njh at nigelhorne.com&gt;&quot;</p>
<p>2025-2026</p> <h2>ORIGINAL AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>ORIGINAL COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
