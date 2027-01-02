---
title: "Array::Iterator::LegacyBiDirectional(3)"
name: "array-iterator-legacybidirectional"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-iterator-legacybidirectional/"
description: "Array::Iterator::LegacyBiDirectional – This is the old BiDirectional code."
---

<h2>VERSION</h2>
<p>Version 0.136</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::Iterator::LegacyBiDirectional;
  # create an instance of the iterator
  my $i = Array::Iterator::LegacyBiDirectional-&gt;new(1 .. 100);
  while ($some_condition_exists) {
      # get the latest item from
      # the iterator
      my $current = $i-&gt;get_next();
      # ...
      if ($something_happens) {
          # back up the iterator
          $current = $i-&gt;get_previous();
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the old BiDirectional code. It is kept for users who want the old way that the pointer was kept. See RT#126034 for further details.</p>
<p>Occasionally it is useful for an iterator to go in both directions, forward and backward. One example would be token processing. When looping though tokens it is sometimes necessary to advance forward looking for a match to a rule. If the match fails, a bi-directional iterator can be moved back so that the next rule can be tried.</p> <h2>METHODS</h2>
<p>This is a subclass of Array::Iterator, only those methods that have been added are documented here, refer to the Array::Iterator documentation for more information.</p>
<dl> 
<dt><b>has_previous([$n])</b></dt> 
<dd>This method works much like &quot;hasNext&quot; does, it will return true (1) unless the beginning of the array has been reached, and false (0) otherwise. <p>Optional argument has the same meaning except that it specifies $nth previous element.</p> </dd> 
<dt><b>previous</b></dt> 
<dd>This method is much like &quot;next&quot;. It will return the previous item in the iterator, and throw an exception if it attempts to reach past the beginning of the array.</dd> 
<dt><b>get_previous</b></dt> 
<dd>This method is much like &quot;get_next&quot;. It will return the previous item in the iterator, and return undef if it attempts to reach past the beginning of the array.</dd> 
<dt><b>look_back([$n])</b></dt> 
<dd>This is the counterpart to &quot;peek&quot;, it will return the previous items in the iterator, but will not affect the internal counter. <p>Optional argument has the same meaning except that it specifies $nth previous element.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This is a subclass of <b>Array::Iterator</b>, please refer to it for more documentation.</p> <h2>MAINTAINER</h2>
<p>Nigel Horne, &quot;&lt;njh at nigelhorne.com&gt;&quot;</p>
<p>2025-2026</p> <h2>ORIGINAL AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>ORIGINAL COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
