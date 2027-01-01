---
title: "Algorithm::Dependency::Weight(3)"
name: "algorithm-dependency-weight"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-weight/"
description: "Algorithm::Dependency::Weight – Calculate dependency 'weights'"
---

<p>Algorithm::Dependency::Weight – Calculate dependency 'weights'</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a source from a file
  my $Source = Algorithm::Dependency::Source-&gt;new( 'file.txt' );
  
  # Create a Weight algorithm object
  my $alg = Algorithm::Dependency::Weight-&gt;new( source =&gt; $Source );
  
  # Find the weight for a single item
  my $weight = $alg-&gt;weight('foo');
  print "The weight of 'foo' is $weight\n";
  
  # Or a group
  my $hash = $alg-&gt;weight_hash('foo', 'bar', 'baz');
  print "The weight of 'foo', 'bar', and 'bar' are $hash-&gt;{foo},"
      . " $hash-&gt;{bar} and $hash-&gt;{baz} respectively\n";
  
  # Or all of the items
  my $all = $alg-&gt;weight_all;
  print "The following is a list from heaviest to lightest:\n";
  foreach ( sort { $all-&gt;{$b} &lt;=&gt; $all-&gt;{$a} } keys %$all ) {
      print "$_: $all-&gt;{$_}\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>In dependency systems, it can often be very useful to calculate an aggregate or sum for one or all items. For example, to find the &quot;naive install weight&quot; of a Perl distribution (where &quot;naive&quot; means you treat each distribution equally), you would want the distribution (1) + all its dependencies (n) + all <b>their</b> dependencies (n2) recursively downwards.</p>
<p>If calculated using a normal Algorithm::Dependency object, the result would be (in a simple systems) equal to:</p>

<pre>  # Create your normal (non-ordered alg:dep)
  my $dependency = Algorithm::Dependency-&gt;new( ... );
  
  # Find the naive weight for an item
  my $weight = scalar($dependency-&gt;schedule('itemname'));
</pre>
<p>&quot;Algorithm::Dependency::Weight&quot; provides a way of doing this with a little more sophistication, and in a way that should work reasonable well across all the Algorithm::Dependency family.</p>
<p>Please note that the this might be a little (or more than a little) slower than it could be for the limited case of generating weights for all of the items at once in a dependency system with no selected items and no circular dependencies. BUT you can at least rely on this class to do the job properly regardless of the particulars of the situation, which is probably more important.</p> <h3>METHODS</h3> <h3>new @params</h3>
<p>The &quot;new&quot; constructor creates a new &quot;Algorithm::Dependency::Weight&quot; object. It takes a number of key/value pairs as parameters (although at the present time only one).</p>
<dl> 
<dt>source =&gt; $Source</dt> 
<dd>The &quot;source&quot; param is mostly the same as for Algorithm::Dependency. The one addition is that as a source you can provide an Algorithm::Dependency object, and the Algorithm::Dependency::Source for that will be used.</dd>
</dl>
<p>Returns a new &quot;Algorithm::Dependency::Weight&quot; object, or &quot;undef&quot; on error.</p> <h3>source</h3>
<p>The &quot;source&quot; accessor returns the source used for the weight calculations.</p>
<p>This will be either the one passed to the constructor, or the source from inside the &quot;Algorithm::Dependency&quot; object passed as the &quot;source&quot; param (<b>not</b> the object itself, <b>its</b> source).</p> <h3>weight $name</h3>
<p>The &quot;weight&quot; method takes the name of a single item and calculates its weight based on the configuration of the &quot;Algorithm::Dependency::Weight&quot; object.</p>
<p>Returns the weight as a scalar (which in the naive case will be an integer, but in more complex uses may be any real number), or &quot;undef&quot; on error.</p> <h3>weight_merged @names</h3>
<p>The &quot;weight_merged&quot; method takes the name of a set of items and calculates an aggregated weight for the whole set.</p>
<p>Returns the weight as a scalar, or &quot;undef&quot; on error.</p> <h3>weight_hash @names</h3>
<p>The &quot;weight_hash&quot; method takes a list of item names, and calculates their weights.</p>
<p>Returns a reference to a &quot;HASH&quot; with the item names as keys and weights as values, or &quot;undef&quot; on error.</p> <h3>weight_all</h3>
<p>The &quot;weight_all&quot; method provides the one-shot method for getting the weights of all items at once. Please note that this does not do anything different or special, but is slightly faster than iterating yourself.</p>
<p>Returns a reference to a &quot;HASH&quot; with the item names as keys and weights as values, or &quot;undef&quot; on error.</p> <h2>TO DO</h2>
<p>- Add support for non-naive weights via either custom code or method name</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency, Algorithm::Dependency::Source</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
