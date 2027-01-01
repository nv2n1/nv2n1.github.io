---
title: "Devel::Cover::Truth_Table(3)"
name: "devel-cover-truth_table"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-truth_table/"
description: "Devel::Cover::Truth_Table – Truth tables for coverage objects."
---

<p>Devel::Cover::Truth_Table – Truth tables for coverage objects.</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::Cover::Truth_Table;
  # $a || $b
  my $or_tt  = Devel::Cover::Truth_Table-&gt;new_primitive('or_3', 0, 1, 1);
  # $c &amp;&amp; $d
  my $and_tt = Devel::Cover::Truth_Table-&gt;new_primitive('and_3', 1, 0, 1);
  # merge contents of $and_tt into right column of $or_tt, to create
  # $a || ($c &amp;&amp; $d)
  $or_tt-&gt;right_merge($and_tt);
  # get a (sorted) textual representation
  my @text = $or_tt-&gt;sort-&gt;text;
  print "$_\n" foreach @text;
  __END__
  A B C |exp|hit
  --------------
  0 0 X | 0 |---
  0 1 0 | 0 |---
  0 1 1 | 1 |+++
  1 X X | 1 |+++
  --------------</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for creating and merging conditional primitives (&quot;$a &amp;&amp; $b&quot;, &quot;$c || $d&quot;, etc.) into more complex composite expressions.</p> <h2>METHODS</h2> <h3>new_primitive($op, @coverage)</h3>
<p>Create a new truth table based on one of the built-in primitives, which are the subclasses of Devel::Cover::DB::Condition. $op is one of the following:</p>
<dl> 
<dt>and_3</dt> 
<dd>&quot;and&quot; or &quot;&amp;&amp;&quot; with three conditional paths.</dd> 
<dt>or_3</dt> 
<dd>&quot;or&quot; or &quot;||&quot; with three conditional paths.</dd> 
<dt>or_2</dt> 
<dd>&quot;or&quot; or &quot;||&quot; with two conditional paths. (i.e., when the right hand side of the expression is a constant)</dd> 
<dt>xor_4</dt> 
<dd>&quot;xor&quot; with four conditional paths.</dd>
</dl>
<p>@coverage is a list booleans identifying which of the possible paths have been covered.</p> <h3><b>sort()</b></h3>
<p>Sorts a truth table (in place) and returns the sorted object.</p> <h3><b>text()</b></h3>
<p>Format a truth table to an array of strings for printing.</p> <h3><b>html()</b></h3>
<p>Format a truth table in HTML.</p> <h3><b>error()</b></h3> <h3><b>percentage()</b></h3>
<p>Determines the proportion of possible conditions that have coverage.</p> <h3>right_merge($sub_table)</h3>
<p>Merge entries from $sub_table into right column of table.</p> <h3>left_merge($sub_table)</h3>
<p>Merge entries from $sub_table into left column of table.</p> <h2>SEE ALSO</h2>
<p>Devel::Cover</p> <h2>LICENSE</h2>
<p>Copyright 2002 Michael Carman &lt;mjcarman@mchsi.com&gt;</p>
<p>This software is free. It is licensed under the same terms as Perl itself. The latest version should be available from: https://pjcj.net</p>
