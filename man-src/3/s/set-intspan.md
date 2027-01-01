---
title: "Set::IntSpan(3)"
name: "set-intspan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-intspan/"
description: "Set::IntSpan – Manages sets of integers"
---

<p>Set::IntSpan – Manages sets of integers</p> <h2>SYNOPSIS</h2>
<pre><code>  # BEGIN { $Set::IntSpan::integer = 1 }
  use Set::IntSpan qw(grep_set map_set grep_spans map_spans);
  # $Set::IntSpan::Empty_String = '-';   # or '';
  $set    = new   Set::IntSpan $set_spec;
  $set    = new   Set::IntSpan @set_specs;
  $valid  = valid Set::IntSpan $run_list;
  $set    = copy  $set $set_spec;
  $run_list = run_list $set;
  @elements = elements $set;
  @sets     = sets     $set;
  @spans    = spans    $set;
  $u_set = union      $set $set_spec;
  $i_set = intersect  $set $set_spec;
  $x_set = xor        $set $set_spec;
  $d_set = diff       $set $set_spec;
  $c_set = complement $set;
  $set-&gt;U($set_spec);   # Union
  $set-&gt;I($set_spec);   # Intersect
  $set-&gt;X($set_spec);   # Xor
  $set-&gt;D($set_spec);   # Diff
  $set-&gt;C;              # Complement
  equal      $set $set_spec
  equivalent $set $set_spec
  superset   $set $set_spec
  subset     $set $set_spec
  $n = cardinality $set;
  $n = size        $set;
  empty      $set
  finite     $set
  neg_inf    $set
  pos_inf    $set
  infinite   $set
  universal  $set
  member     $set $n;
  insert     $set $n;
  remove     $set $n;
  $min = min $set;
  $max = max $set;
  $holes   = holes $set;
  $cover   = cover $set;
  $inset   = inset $set $n;
  $smaller = trim  $set $n;
  $bigger  = pad   $set $n;
  $subset  = grep_set   { ... } $set;
  $mapset  = map_set    { ... } $set;
  $subset  = grep_spans { ... } $set;
  $mapset  = map_spans  { ... } $set;
  for ($element=$set-&gt;first; defined $element; $element=$set-&gt;next) { ... }
  for ($element=$set-&gt;last ; defined $element; $element=$set-&gt;prev) { ... }
  $element = $set-&gt;start($n);
  $element = $set-&gt;current;
  $n       = $set-&gt;at($i);
  $slice   = $set-&gt;slice($from, $to);
  $i       = $set-&gt;ord($n);
  $i       = $set-&gt;span_ord($n);</code></pre><h3>Operator overloads</h3><pre><code>  $u_set =  $set + $set_spec;   # union
  $i_set =  $set * $set_spec;   # intersect
  $x_set =  $set ^ $set_spec;   # xor
  $d_set =  $set - $set_spec;   # diff
  $c_set = ~$set;               # complement
  $set += $set_spec;            # union
  $set *= $set_spec;            # intersect
  $set ^= $set_spec;            # xor
  $set -= $set_spec;            # diff
  $set eq $set_spec             # equal
  $set ne $set_spec             # not equal
  $set le $set_spec             # subset
  $set lt $set_spec             # proper subset
  $set ge $set_spec             # superset
  $set gt $set_spec             # proper superset
  # compare sets by cardinality
  $set1 ==  $set2
  $set1 !=  $set2
  $set1 &lt;=  $set2
  $set1 &lt;   $set2
  $set1 &gt;=  $set2
  $set1 &gt;   $set2
  $set1 &lt;=&gt; $set2
  # compare cardinality of set to an integer
  $set1 ==  $n
  $set1 !=  $n
  $set1 &lt;=  $n
  $set1 &lt;   $n
  $set1 &gt;=  $n
  $set1 &gt;   $n
  $set1 &lt;=&gt; $n
  @sorted = sort @sets;         # sort sets by cardinality
  if ($set) { ... }             # true if $set is not empty
  print "$set\n";               # stringizes to the run list</code></pre><h2>EXPORTS</h2> <h3>@EXPORT</h3>
<p>Nothing</p> <h3>@EXPORT_OK</h3>
<p>&quot;grep_set&quot;, &quot;map_set&quot;, &quot;grep_spans&quot;, &quot;map_spans&quot;</p> <h2>DESCRIPTION</h2>
<p>&quot;Set::IntSpan&quot; manages sets of integers. It is optimized for sets that have long runs of consecutive integers. These arise, for example, in .newsrc files, which maintain lists of articles:</p>

<pre>  alt.foo: 1-21,28,31
  alt.bar: 1-14192,14194,14196-14221
</pre>
<p>A run of consecutive integers is also called a <i>span</i>.</p>
<p>Sets are stored internally in a run-length coded form. This provides for both compact storage and efficient computation. In particular, set operations can be performed directly on the encoded representation.</p>
<p>&quot;Set::IntSpan&quot; is designed to manage finite sets. However, it can also represent some simple infinite sets, such as { x | x&gt;n }. This allows operations involving complements to be carried out consistently, without having to worry about the actual value of INT_MAX on your machine.</p> <h2>SPANS</h2>
<p>A <i>span</i> is a run of consecutive integers. A span may be represented by an array reference, in any of 5 forms:</p> <h3>Finite forms</h3>
<pre>    Span                Set
  [ $n,    $n    ]      { n }
  [ $a,    $b    ]      { x | a&lt;=x &amp;&amp; x&lt;=b}
</pre> <h3>Infinite forms</h3>
<pre>    Span                Set
  [ undef, $b    ]      { x | x&lt;=b }
  [ $a   , undef ]      { x | x&gt;=a }
  [ undef, undef ]      The set of all integers
</pre>
<p>Some methods operate directly on spans.</p> <h2>SET SPECIFICATIONS</h2>
<p>Many of the methods take a <i>set specification</i>. There are four kinds of set specifications.</p> <h3>Empty</h3>
<p>If a set specification is omitted, then the empty set is assumed. Thus,</p>

<pre>  $set = new Set::IntSpan;
</pre>
<p>creates a new, empty set. Similarly,</p>

<pre>  copy $set;
</pre>
<p>removes all elements from $set.</p> <h3>Object reference</h3>
<p>If an object reference is given, it is taken to be a &quot;Set::IntSpan&quot; object.</p> <h3>Run list</h3>
<p>If a string is given, it is taken to be a <i>run list</i>. A run list specifies a set using a syntax similar to that in newsrc files.</p>
<p>A run list is a comma-separated list of <i>runs</i>. Each run specifies a set of consecutive integers. The set is the union of all the runs.</p>
<p>Runs may be written in any of 5 forms.</p>
<p><i>Finite forms</i></p>
<dl> 
<dt>n</dt> 
<dd>{ n }</dd> 
<dt>a-b</dt> 
<dd>{ x | a&lt;=x &amp;&amp; x&lt;=b }</dd>
</dl>
<p><i>Infinite forms</i></p>
<dl> 
<dt>(-n</dt> 
<dd>{ x | x&lt;=n }</dd> 
<dt>n-)</dt> 
<dd>{ x | x&gt;=n }</dd> 
<dt>(-)</dt> 
<dd>The set of all integers</dd>
</dl>
<p><i>Empty forms</i></p>
<p>The empty set is consistently written as '' (the null string). It is also denoted by the special form '-' (a single dash).</p>
<p><i>Restrictions</i></p>
<p>The runs in a run list must be disjoint, and must be listed in increasing order.</p>
<p>Valid characters in a run list are 0-9, '(', ')', '-' and ','. White space and underscore (_) are ignored. Other characters are not allowed.</p>
<p><i>Examples</i></p>

<pre>  Run list          Set
  &quot;-&quot;               { }
  &quot;1&quot;               { 1 }
  &quot;1-2&quot;             { 1, 2 }
  &quot;-5--1&quot;           { -5, -4, -3, -2, -1 }
  &quot;(-)&quot;             the integers
  &quot;(--1&quot;            the negative integers
  &quot;1-3, 4, 18-21&quot;   { 1, 2, 3, 4, 18, 19, 20, 21 }
</pre> <h3>Array reference</h3>
<p>If an array reference is given, then the elements of the array specify the elements of the set. The array may contain</p>
<ul> <li>integers</li> <li>spans</li>
</ul>
<p>The set is the union of all the integers and spans in the array. The integers and spans need not be disjoint. The integers and spans may be in any order.</p>
<p><i>Examples</i></p>

<pre>  Array ref                         Set
  [ ]                               { }
  [ 1, 1 ]                          { 1 }
  [ 1, 3, 2 ]                       { 1, 2, 3 }
  [ 1, [ 5, 8 ], 5, [ 7, 9 ], 2 ]   { 1, 2, 5, 6, 7, 8, 9 }
  [ undef, undef ]                  the integers
  [ undef, -1 ]                     the negative integers
</pre> <h2>ITERATORS</h2>
<p>Each set has a single <i>iterator</i>, which is shared by all calls to &quot;first&quot;, &quot;last&quot;, &quot;start&quot;, &quot;next&quot;, &quot;prev&quot;, and &quot;current&quot;. At all times, the iterator is either an element of the set, or &quot;undef&quot;.</p>
<p>&quot;first&quot;, &quot;last&quot;, and &quot;start&quot; set the iterator; &quot;next&quot;, and &quot;prev&quot; move it; and &quot;current&quot; returns it. Calls to these methods may be freely intermixed.</p>
<p>Using &quot;next&quot; and &quot;prev&quot;, a single loop can move both forwards and backwards through a set. Using &quot;start&quot;, a loop can iterate over portions of an infinite set.</p> <h2>METHODS</h2> <h3>Creation</h3>
<dl> 
<dt><i></i><i>$set</i><i></i> = &quot;new&quot; &quot;Set::IntSpan&quot; <i></i><i>$set_spec</i><i></i></dt> 
 
<dt><i></i><i>$set</i><i></i> = &quot;new&quot; &quot;Set::IntSpan&quot; <i></i><i>@set_specs</i><i></i></dt> 
<dd>Creates and returns a &quot;Set::IntSpan&quot; object. <p>The initial contents of the set are given by <i></i><i>$set_spec</i><i></i>, or by the union of all the <i></i><i>@set_specs</i><i></i>.</p> </dd> 
<dt><i></i><i>$ok</i><i></i> = &quot;valid&quot; &quot;Set::IntSpan&quot; <i></i><i>$run_list</i><i></i></dt> 
<dd>Returns true if <i></i><i>$run_list</i><i></i> is a valid run list. Otherwise, returns false and leaves an error message in $@.</dd> 
<dt><i></i><i>$set</i><i></i> = &quot;copy&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Copies <i></i><i>$set_spec</i><i></i> into <i></i><i>$set</i><i></i>. The previous contents of <i></i><i>$set</i><i></i> are lost. For convenience, &quot;copy&quot; returns <i></i><i>$set</i><i></i>.</dd> 
<dt><i></i><i>$run_list</i><i></i> = &quot;run_list&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns a run list that represents <i></i><i>$set</i><i></i>. The run list will not contain white space. <i></i><i>$set</i><i></i> is not affected. <p>By default, the empty set is formatted as '-'; a different string may be specified in $Set::IntSpan::Empty_String.</p> </dd> 
<dt><i></i><i>@elements</i><i></i> = &quot;elements&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns an array containing the elements of <i></i><i>$set</i><i></i>. The elements will be sorted in numerical order. In scalar context, returns an array reference. <i></i><i>$set</i><i></i> is not affected.</dd> 
<dt><i></i><i>@sets</i><i></i> = &quot;sets&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the runs in <i></i><i>$set</i><i></i>, as a list of &quot;Set::IntSpan&quot; objects. The sets in the list are in order.</dd> 
<dt><i></i><i>@spans</i><i></i> = &quot;spans&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the runs in <i></i><i>$set</i><i></i>, as a list of the form  <pre>  ([$a1, $b1],
   [$a2, $b2],
   ...
   [$aN, $bN])
    </pre> <p>If a run contains only a single integer, then the upper and lower bounds of the corresponding span will be equal.</p> <p>If the set has no lower bound, then $a1 will be &quot;undef&quot;. Similarly, if the set has no upper bound, then $bN will be &quot;undef&quot;.</p> <p>The runs in the list are in order.</p> </dd>
</dl> <h3>Set operations</h3>
<p>For these operations, a new &quot;Set::IntSpan&quot; object is created and returned. The operands are not affected.</p>
<dl> 
<dt><i></i><i>$u_set</i><i></i> = &quot;union&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns the set of integers in either <i></i><i>$set</i><i></i> or <i></i><i>$set_spec</i><i></i>.</dd> 
<dt><i></i><i>$i_set</i><i></i> = &quot;intersect&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns the set of integers in both <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i>.</dd> 
<dt><i></i><i>$x_set</i><i></i> = &quot;xor&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns the set of integers in <i></i><i>$set</i><i></i> or <i></i><i>$set_spec</i><i></i>, but not both.</dd> 
<dt><i></i><i>$d_set</i><i></i> = &quot;diff&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns the set of integers in <i></i><i>$set</i><i></i> but not in <i></i><i>$set_spec</i><i></i>.</dd> 
<dt><i></i><i>$c_set</i><i></i> = &quot;complement&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the set of integers that are not in <i></i><i>$set</i><i></i>.</dd>
</dl> <h3>Mutators</h3>
<p>By popular demand, &quot;Set::IntSpan&quot; now has mutating forms of the binary set operations. These methods alter the object on which they are called.</p>
<dl> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;U&quot;(<i></i><i>$set_spec</i><i></i>)</dt> 
<dd>Makes <i></i><i>$set</i><i></i> the union of <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i>. Returns <i></i><i>$set</i><i></i>.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;I&quot;(<i></i><i>$set_spec</i><i></i>)</dt> 
<dd>Makes <i></i><i>$set</i><i></i> the intersection of <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i>. Returns <i></i><i>$set</i><i></i>.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;X&quot;(<i></i><i>$set_spec</i><i></i>)</dt> 
<dd>Makes <i></i><i>$set</i><i></i> the symmetric difference of <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i>. Returns <i></i><i>$set</i><i></i>.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;D&quot;(<i></i><i>$set_spec</i><i></i>)</dt> 
<dd>Makes <i></i><i>$set</i><i></i> the difference of <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i>. Returns <i></i><i>$set</i><i></i>.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;C&quot;</dt> 
<dd>Converts <i></i><i>$set</i><i></i> to its own complement. Returns <i></i><i>$set</i><i></i>.</dd>
</dl> <h3>Comparison</h3>
<dl> 
<dt>&quot;equal&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i> contain the same elements.</dd> 
<dt>&quot;equivalent&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> and <i></i><i>$set_spec</i><i></i> contain the same number of elements. All infinite sets are equivalent.</dd> 
<dt>&quot;superset&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> is a superset of <i></i><i>$set_spec</i><i></i>.</dd> 
<dt>&quot;subset&quot; <i></i><i>$set</i><i></i> <i></i><i>$set_spec</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> is a subset of <i></i><i>$set_spec</i><i></i>.</dd>
</dl> <h3>Cardinality</h3>
<dl> 
<dt><i></i><i>$n</i><i></i> = &quot;cardinality&quot; <i></i><i>$set</i><i></i></dt> 
 
<dt><i></i><i>$n</i><i></i> = &quot;size&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the number of elements in <i></i><i>$set</i><i></i>. Returns -1 for infinite sets. &quot;size&quot; is provided as an alias for &quot;cardinality&quot;.</dd> 
<dt>&quot;empty&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> is empty.</dd> 
<dt>&quot;finite&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> is finite.</dd> 
<dt>&quot;neg_inf&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> contains {x | x&lt;n} for some n.</dd> 
<dt>&quot;pos_inf&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> contains {x | x&gt;n} for some n.</dd> 
<dt>&quot;infinite&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> is infinite.</dd> 
<dt>&quot;universal&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns true iff <i></i><i>$set</i><i></i> contains all integers.</dd>
</dl> <h3>Membership</h3>
<dl> 
<dt>&quot;member&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
<dd>Returns true iff the integer <i></i><i>$n</i><i></i> is a member of <i></i><i>$set</i><i></i>.</dd> 
<dt>&quot;insert&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
<dd>Inserts the integer <i></i><i>$n</i><i></i> into <i></i><i>$set</i><i></i>. Does nothing if <i></i><i>$n</i><i></i> is already a member of <i></i><i>$set</i><i></i>.</dd> 
<dt>&quot;remove&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
<dd>Removes the integer <i></i><i>$n</i><i></i> from <i></i><i>$set</i><i></i>. Does nothing if <i></i><i>$n</i><i></i> is not a member of <i></i><i>$set</i><i></i>.</dd>
</dl> <h3>Extrema</h3>
<dl> 
<dt>&quot;min&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the smallest element of <i></i><i>$set</i><i></i>, or &quot;undef&quot; if there is none.</dd> 
<dt>&quot;max&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns the largest element of <i></i><i>$set</i><i></i>, or &quot;undef&quot; if there is none.</dd>
</dl> <h3>Spans</h3>
<dl> 
<dt><i></i><i>$holes</i><i></i> = &quot;holes&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns a set containing all the holes in <i></i><i>$set</i><i></i>, that is, all the integers that are in-between spans of <i></i><i>$set</i><i></i>. <p>&quot;holes&quot; is always a finite set.</p> </dd> 
<dt><i></i><i>$cover</i><i></i> = &quot;cover&quot; <i></i><i>$set</i><i></i></dt> 
<dd>Returns a set consisting of a single span from <i></i><i>$set</i><i></i>-&gt;&quot;min&quot; to <i></i><i>$set</i><i></i>-&gt;&quot;max&quot;. This is the same as  <pre>  union $set $set-&gt;holes
    </pre> </dd> 
<dt><i></i><i>$inset</i><i></i> = &quot;inset&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
 
<dt><i></i><i>$smaller</i><i></i> = &quot;trim&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
 
<dt><i></i><i>$bigger</i><i></i> = &quot;pad&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i></dt> 
<dd>&quot;inset&quot; returns a set constructed by removing <i></i><i>$n</i><i></i> integers from each end of each span of <i></i><i>$set</i><i></i>. If <i></i><i>$n</i><i></i> is negative, then -<i></i><i>$n</i><i></i> integers are added to each end of each span. <p>In the first case, spans may vanish from the set; in the second case, holes may vanish.</p> <p>&quot;trim&quot; is provided as a synonym for &quot;inset&quot;.</p> <p>&quot;pad&quot; <i></i><i>$set</i><i></i> <i></i><i>$n</i><i></i> is the same as &quot;inset&quot; <i></i><i>$set</i><i></i> -<i></i><i>$n</i><i></i>.</p> </dd>
</dl> <h3>Iterators</h3>
<dl> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;first&quot;</dt> 
<dd>Sets the iterator for <i></i><i>$set</i><i></i> to the smallest element of <i></i><i>$set</i><i></i>. If there is no smallest element, sets the iterator to &quot;undef&quot;. Returns the iterator.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;last&quot;</dt> 
<dd>Sets the iterator for <i></i><i>$set</i><i></i> to the largest element of <i></i><i>$set</i><i></i>. If there is no largest element, sets the iterator to &quot;undef&quot;. Returns the iterator.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;start&quot;(<i></i><i>$n</i><i></i>)</dt> 
<dd>Sets the iterator for <i></i><i>$set</i><i></i> to <i></i><i>$n</i><i></i>. If <i></i><i>$n</i><i></i> is not an element of <i></i><i>$set</i><i></i>, sets the iterator to &quot;undef&quot;. Returns the iterator.</dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;next&quot;</dt> 
<dd>Sets the iterator for <i></i><i>$set</i><i></i> to the next element of <i></i><i>$set</i><i></i>. If there is no next element, sets the iterator to &quot;undef&quot;. Returns the iterator. <p>&quot;next&quot; will return &quot;undef&quot; only once; the next call to &quot;next&quot; will reset the iterator to the smallest element of <i></i><i>$set</i><i></i>.</p> </dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;prev&quot;</dt> 
<dd>Sets the iterator for <i></i><i>$set</i><i></i> to the previous element of <i></i><i>$set</i><i></i>. If there is no previous element, sets the iterator to &quot;undef&quot;. Returns the iterator. <p>&quot;prev&quot; will return &quot;undef&quot; only once; the next call to &quot;prev&quot; will reset the iterator to the largest element of <i></i><i>$set</i><i></i>.</p> </dd> 
<dt><i></i><i>$set</i><i></i>-&gt;&quot;current&quot;</dt> 
<dd>Returns the iterator for <i></i><i>$set</i><i></i>.</dd>
</dl> <h3>Indexing</h3>
<p>The elements of a set are kept in numerical order. These methods index into the set based on this ordering.</p>
<dl> 
<dt><i></i><i>$n</i><i></i> = <i></i><i>$set</i><i></i>-&gt;&quot;at&quot;($i)</dt> 
<dd>Returns the <i></i><i>$i</i><i></i>th element of <i></i><i>$set</i><i></i>, or &quot;undef&quot; if there is no <i></i><i>$i</i><i></i>th element. Negative indices count backwards from the end of the set. <p>Dies if</p> </dd>
</dl> <ul> <li><i></i><i>$i</i><i></i> is non-negative and <i></i><i>$set</i><i></i> is &quot;neg_inf&quot;</li> <li><i></i><i>$i</i><i></i> is negative and <i></i><i>$set</i><i></i> is &quot;pos_inf&quot;</li>
</ul> 
<dl> 
<dt><i></i><i>$slice</i><i></i> = <i></i><i>$set</i><i></i>-&gt;&quot;slice&quot;(<i></i><i>$from</i><i></i>, <i></i><i>$to</i><i></i>)</dt> 
<dd>Returns a &quot;Set::IntSpan&quot; object containing the elements of <i></i><i>$set</i><i></i> at indices <i></i><i>$from</i><i></i>..<i></i><i>$to</i><i></i>. Negative indices count backwards from the end of the set. <p>Dies if</p> </dd>
</dl> <ul> <li><i></i><i>$from</i><i></i> is non-negative and <i></i><i>$set</i><i></i> is &quot;neg_inf&quot;</li> <li><i></i><i>$from</i><i></i> is negative and <i></i><i>$set</i><i></i> is &quot;pos_inf&quot;</li>
</ul> 
<dl> 
<dt><i></i><i>$i</i><i></i> = <i></i><i>$set</i><i></i>-&gt;&quot;ord&quot;($n)</dt> 
<dd>The inverse of &quot;at&quot;. <p>Returns the index <i></i><i>$i</i><i></i> of the integer <i></i><i>$n</i><i></i> in <i></i><i>$set</i><i></i>, or &quot;undef&quot; if <i></i><i>$n</i><i></i> if not an element of <i></i><i>$set</i><i></i>.</p> <p>Dies if <i></i><i>$set</i><i></i> is &quot;neg_inf&quot;.</p> </dd> 
<dt><i></i><i>$i</i><i></i> = <i></i><i>$set</i><i></i>-&gt;&quot;span_ord&quot;($n)</dt> 
<dd>Returns the index <i></i><i>$i</i><i></i> of the span containing the integer <i></i><i>$n</i><i></i>, or &quot;undef&quot; if <i></i><i>$n</i><i></i> if not an element of <i></i><i>$set</i><i></i>. <p>To recover the span containing <i></i><i>$n</i><i></i>, write</p>  <pre>  ($set-&gt;spans)[$i]
    </pre> </dd>
</dl> <h2>OPERATOR OVERLOADS</h2>
<p>For convenience, some operators are overloaded on &quot;Set::IntSpan&quot; objects.</p> <h3>set operations</h3>
<p>One operand must be a &quot;Set::IntSpan&quot; object. The other operand may be a &quot;Set::IntSpan&quot; object or a set specification.</p>

<pre>  $u_set =  $set + $set_spec;   # union
  $i_set =  $set * $set_spec;   # intersect
  $x_set =  $set ^ $set_spec;   # xor
  $d_set =  $set - $set_spec;   # diff
  $c_set = ~$set;               # complement
  $set += $set_spec;            # union
  $set *= $set_spec;            # intersect
  $set ^= $set_spec;            # xor
  $set -= $set_spec;            # diff
</pre> <h3>equality</h3>
<p>The string comparison operations are overloaded to compare sets for equality and containment. One operand must be a &quot;Set::IntSpan&quot; object. The other operand may be a &quot;Set::IntSpan&quot; object or a set specification.</p>

<pre>  $set eq $set_spec             # equal
  $set ne $set_spec             # not equal
  $set le $set_spec             # subset
  $set lt $set_spec             # proper subset
  $set ge $set_spec             # superset
  $set gt $set_spec             # proper superset
</pre> <h3>equivalence</h3>
<p>The numerical comparison operations are overloaded to compare sets by cardinality. One operand must be a &quot;Set::IntSpan&quot; object. The other operand may be a &quot;Set::IntSpan&quot; object or an integer.</p>

<pre>  $set1 ==  $set2
  $set1 !=  $set2
  $set1 &lt;=  $set2
  $set1 &lt;   $set2
  $set1 &gt;=  $set2
  $set1 &gt;   $set2
  $set1 &lt;=&gt; $set2
  $set1 cmp $set2
  $set1 ==  $n
  $set1 !=  $n
  $set1 &lt;=  $n
  $set1 &lt;   $n
  $set1 &gt;=  $n
  $set1 &gt;   $n
  $set1 &lt;=&gt; $n
  $set1 cmp $n
</pre>
<p>N.B. The &quot;cmp&quot; operator is overloaded to compare sets by cardinality, not containment. This is done so that</p>

<pre>  sort @sets
</pre>
<p>will sort a list of sets by cardinality.</p> <h3>conversion</h3>
<p>In boolean context, a &quot;Set::IntSpan&quot; object evaluates to true if it is not empty.</p>
<p>A &quot;Set::IntSpan&quot; object stringizes to its run list.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><i></i><i>$sub_set</i><i></i> = &quot;grep_set&quot; { ... } <i></i><i>$set</i><i></i></dt> 
<dd>Evaluates the BLOCK for each integer in <i></i><i>$set</i><i></i> (locally setting $_ to each integer) and returns a &quot;Set::IntSpan&quot; object containing those integers for which the BLOCK returns TRUE. <p>Returns &quot;undef&quot; if <i></i><i>$set</i><i></i> is infinite.</p> </dd> 
<dt><i></i><i>$map_set</i><i></i> = &quot;map_set&quot; { ... } <i></i><i>$set</i><i></i></dt> 
<dd>Evaluates the BLOCK for each integer in <i></i><i>$set</i><i></i> (locally setting $_ to each integer) and returns a &quot;Set::IntSpan&quot; object containing all the integers returned as results of all those evaluations. <p>Evaluates the BLOCK in list context, so each element of <i></i><i>$set</i><i></i> may produce zero, one, or more elements in the returned set. The elements may be returned in any order, and need not be disjoint.</p> <p>Returns &quot;undef&quot; if <i></i><i>$set</i><i></i> is infinite.</p> </dd> 
<dt><i></i><i>$sub_set</i><i></i> = &quot;grep_spans&quot; { ... } <i></i><i>$set</i><i></i></dt> 
<dd>Evaluates the BLOCK for each span in <i></i><i>$set</i><i></i> and returns a &quot;Set::IntSpan&quot; object containing those spans for which the BLOCK returns TRUE. <p>Within BLOCK, $_ is locally set to an array ref of the form</p>  <pre>  [ $lower, $upper ]
    </pre> <p>where <i></i><i>$lower</i><i></i> and <i></i><i>$upper</i><i></i> are the bounds of the span. If the span contains only one integer, then <i></i><i>$lower</i><i></i> and <i></i><i>$upper</i><i></i> will be equal. If the span is unbounded, then the corresponding element(s) of the array will be &quot;undef&quot;.</p> </dd> 
<dt><i></i><i>$map_set</i><i></i> = &quot;map_spans&quot; { ... } <i></i><i>$set</i><i></i></dt> 
<dd>Evaluates the BLOCK for each span in <i></i><i>$set</i><i></i>, and returns a &quot;Set::IntSpan&quot; object consisting of the union of all the spans returned as results of all those evaluations. <p>Within BLOCK, $_ is locally set to an array ref of the form</p>  <pre>  [ $lower, $upper ]
    </pre> <p>as described above for &quot;grep_spans&quot;. Each evaluation of BLOCK must return a list of spans. Each returned list may contain zero, one, or more spans. Spans may be returned in any order, and need not be disjoint. However, for each bounded span, the constraint</p>  <pre>  $lower &lt;= $upper
    </pre> <p>must hold.</p> </dd>
</dl> <h2>CLASS VARIABLES</h2>
<dl> 
<dt>$Set::IntSpan::Empty_String</dt> 
<dd>$Set::IntSpan::Empty_String contains the string that is returned when &quot;run_list&quot; is called on the empty set. $Empty_String is initially '-'; alternatively, it may be set to ''. Other values should be avoided, to ensure that &quot;run_list&quot; always returns a valid run list. <p>&quot;run_list&quot; accesses $Empty_String through a reference stored in <i></i><i>$set</i><i></i>-&gt;{&quot;empty_string&quot;}. Subclasses that wish to override the value of $Empty_String can reassign this reference.</p> </dd> 
<dt>$Set::IntSpan::integer</dt> 
<dd>Up until version 1.16, &quot;Set::IntSpan&quot; specified &quot;use integer&quot;, because they were sets of...you know...integers. As of 2012, users are reporting newsgroups with article numbers above 0x7fffffff, which break &quot;Set::IntSpan&quot; on 32-bit processors. <p>Version 1.17 removes &quot;use integer&quot; by default. This extends the usable range of &quot;Set::IntSpan&quot; to the number of bits in the mantissa of your floating point representation. For IEEE 754 doubles, this is 53 bits, or around 9e15.</p> <p>I benchmarked &quot;Set::IntSpan&quot; on a Pentium 4, and it looks like &quot;use integer&quot; provides a 2% to 4% speedup, depending on the application.</p> <p>If you want &quot;use integer&quot; back, either for performance, or because you are somehow dependent on its semantics, write</p>  <pre>  BEGIN { $Set::IntSpan::integer = 1 }
  use Set::IntSpan;
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Any method (except &quot;valid&quot;) will &quot;die&quot; if it is passed an invalid run list.</p>
<dl> 
<dt>&quot;Set::IntSpan::_copy_run_list: Bad syntax:&quot; <i></i><i>$runList</i><i></i></dt> 
<dd>(F) <i></i><i>$run_list</i><i></i> has bad syntax</dd> 
<dt>&quot;Set::IntSpan::_copy_run_list: Bad order:&quot; <i></i><i>$runList</i><i></i></dt> 
<dd>(F) <i></i><i>$run_list</i><i></i> has overlapping runs or runs that are out of order.</dd> 
<dt>&quot;Set::IntSpan::elements: infinite set&quot;</dt> 
<dd>(F) An infinite set was passed to &quot;elements&quot;.</dd> 
<dt>&quot;Set::IntSpan::at: negative infinite set&quot;</dt> 
<dd>(F) &quot;at&quot; was called with a non-negative index on a negative infinite set.</dd> 
<dt>&quot;Set::IntSpan::at: positive infinite set&quot;</dt> 
<dd>(F) &quot;at&quot; was called with a negative index on a positive infinite set.</dd> 
<dt>&quot;Set::IntSpan::slice: negative infinite set&quot;</dt> 
<dd>(F) &quot;slice&quot; was called with <i></i><i>$from</i><i></i> non-negative on a negative infinite set.</dd> 
<dt>&quot;Set::IntSpan::slice: positive infinite set&quot;</dt> 
<dd>(F) &quot;slice&quot; was called with <i></i><i>$from</i><i></i> negative on a positive infinite set.</dd> 
<dt>&quot;Set::IntSpan::ord: negative infinite set&quot;</dt> 
<dd>(F) &quot;ord&quot; was called on a negative infinite set.</dd> 
<dt>Out of memory!</dt> 
<dd>(X) &quot;elements&quot; <i></i><i>$set</i><i></i> can generate an &quot;Out of memory!&quot; message on sufficiently large finite sets.</dd>
</dl> <h2>NOTES</h2> <h3>Traps</h3>
<p>Beware of forms like</p>

<pre>  union $set [1..5];
</pre>
<p>This passes an element of @set to union, which is probably not what you want. To force interpretation of $set and [1..5] as separate arguments, use forms like</p>

<pre>    union $set +[1..5];
</pre>
<p>or</p>

<pre>    $set-&gt;union([1..5]);
</pre> <h3>grep_set and map_set</h3>
<p>&quot;grep_set&quot; and &quot;map_set&quot; make it easy to construct sets for which the internal representation used by &quot;Set::IntSpan&quot; is <i>not</i> small. Consider:</p>

<pre>  $billion = new Set::IntSpan '0-1_000_000_000';   # OK
  $odd     = grep_set { $_ &amp; 1 } $billion;         # trouble
  $even    = map_set  { $_ * 2 } $billion;         # double trouble
</pre> <h3>Error handling</h3>
<p>There are two common approaches to error handling: exceptions and return codes. There seems to be some religion on the topic, so &quot;Set::IntSpan&quot; provides support for both.</p>
<p>To catch exceptions, protect method calls with an eval:</p>

<pre>    $run_list = &lt;STDIN&gt;;
    eval { $set = new Set::IntSpan $run_list };
    $@ and print &quot;$@: try again\n&quot;;
</pre>
<p>To check return codes, use an appropriate method call to validate arguments:</p>

<pre>    $run_list = &lt;STDIN&gt;;
    if (valid Set::IntSpan $run_list)
       { $set = new Set::IntSpan $run_list }
    else
       { print &quot;$@ try again\n&quot; }
</pre>
<p>Similarly, use &quot;finite&quot; to protect calls to &quot;elements&quot;:</p>

<pre>    finite $set and @elements = elements $set;
</pre>
<p>Calling &quot;elements&quot; on a large, finite set can generate an &quot;Out of memory!&quot; message, which cannot (easily) be trapped. Applications that must retain control after an error can use &quot;intersect&quot; to protect calls to &quot;elements&quot;:</p>

<pre>    @elements = elements { intersect $set &quot;-1_000_000 - 1_000_000&quot; };
</pre>
<p>or check the size of $set first:</p>

<pre>    finite $set and cardinality $set &lt; 2_000_000 and @elements = elements $set;
</pre> <h3>Limitations</h3>
<p>Although &quot;Set::IntSpan&quot; can represent some infinite sets, it does <i>not</i> perform infinite-precision arithmetic. Therefore, finite elements are restricted to the range of integers on your machine.</p> <h3>Extensions</h3>
<p>Users report that you can construct Set::IntSpan objects on anything that behaves like an integer. For example:</p>

<pre>    $x   = new Math::BigInt ...;
    $set = new Set::Intspan [ [ $x, $x+5 ] ];
</pre>
<p>I'm not documenting this as supported behavior, because I don't have the resources to test it, but I'll try not to break it. If anyone finds problems with it, let me know.</p> <h3>Roots</h3>
<p>The sets implemented here are based on a Macintosh data structure called a <i>region</i>. See Inside Macintosh for more information.</p>
<p>&quot;Set::IntSpan&quot; was originally written to manage run lists for the &quot;News::Newsrc&quot; module.</p> <h2>AUTHOR</h2>
<p>Steven McDougall &lt;swmcd@world.std.com&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>Malcolm Cook &lt;mec@stowers-institute.org&gt;</li> <li>David Hawthorne &lt;dsrthorne@hotmail.com&gt;</li> <li>Martin Krzywinski &lt;martink@bcgsc.ca&gt;</li> <li>Marc Lehmann &lt;schmorp@schmorp.de&gt;</li> <li>Andrew Olson &lt;aolson@me.com&gt;</li> <li>Nicholas Redgrave &lt;baron@bologrew.net&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-2013 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
