---
title: "Syntax::Keyword::Gather(3)"
name: "syntax-keyword-gather"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-keyword-gather/"
description: "Syntax::Keyword::Gather – Implements the Perl 6 'gather/take' control structure in Perl 5"
---

<p>Syntax::Keyword::Gather – Implements the Perl 6 'gather/take' control structure in Perl 5</p> <h2>VERSION</h2>
<p>version 1.003002</p> <h2>SYNOPSIS</h2>
<pre><code> use Syntax::Keyword::Gather;
 my @list = gather {
    # Try to extract odd numbers and odd number names...
    for (@data) {
       if (/(one|three|five|seven|nine)$/) { take qq{'$_'} }
       elsif (/^\d+$/ &amp;&amp; $_ %2)            { take $_ }
    }
    # But use the default set if there aren't any of either...
    take @defaults unless gathered;
 }</code></pre><p>or to use the stuff that Sub::Exporter gives us, try</p><pre><code> # this is a silly idea
 use syntax gather =&gt; {
   gather =&gt; { -as =&gt; 'bake' },
   take   =&gt; { -as =&gt; 'cake' },
 };
 my @vals = bake { cake (1...10) };</code></pre><h2>DESCRIPTION</h2>
<p>Perl 6 provides a new control structure -- &quot;gather&quot; -- that allows lists to be constructed procedurally, without the need for a temporary variable. Within the block/closure controlled by a &quot;gather&quot; any call to &quot;take&quot; pushes that call's argument list to an implicitly created array. &quot;take&quot; returns the number of elements it took. This module implements that control structure.</p>
<p>At the end of the block's execution, the &quot;gather&quot; returns the list of values stored in the array (in a list context) or a reference to the array (in a scalar context).</p>
<p>For example, instead of writing:</p>

<pre> print do {
    my @wanted;
    while (my $line = &lt;&gt;) {
       push @wanted, $line  if $line =~ /\D/;
       push @wanted, -$line if some_other_condition($line);
    }
    push @wanted, 'EOF';
    join q{, }, @wanted;
 };
</pre>
<p>instead we can write:</p>

<pre> print join q{, }, gather {
    while (my $line = &lt;&gt;) {
       take $line  if $line =~ /\D/;
       take -$line if some_other_condition($line);
    }
    take 'EOF';
 }
</pre>
<p>and instead of:</p>

<pre> my $text = do {
    my $string;
    while (&lt;&gt;) {
       next if /^#|^\s*$/;
       last if /^__[DATA|END]__\n$/;
       $string .= $_;
    }
    $string;
 };
</pre>
<p>we could write:</p>

<pre> my $text = join q{}, gather {
    while (&lt;&gt;) {
       next if /^#|^\s*$/;
       last if /^__[DATA|END]__\n$/;
       take $_;
    }
 };
</pre>
<p>There is also a third function -- &quot;gathered&quot; -- which returns a reference to the implicit array being gathered. This is useful for handling defaults:</p>

<pre> my @odds = gather {
    for @data {
       take $_ if $_ % 2;
       take to_num($_) if /[one|three|five|nine]$/;
    }
    take (1,3,5,7,9) unless gathered;
 }
</pre>
<p>Note that -- as the example above implies -- the &quot;gathered&quot; function returns a special Perl 5 array reference that acts like a Perl 6 array reference in boolean, numeric, and string contexts.</p>
<p>It's also handy for creating the implicit array by some process more complex than by simple sequential pushing. For example, if we needed to prepend a count of non-numeric items:</p>

<pre> my @odds = gather {
    for @data {
       take $_ if $_ %2;
       take to_num($_) if /[one|three|five|seven|nine]$/;
    }
    unshift gathered, +grep(/[a-z]/i, @data);
 }
</pre>
<p>Conceptually &quot;gather&quot;/&quot;take&quot; is the generalized form from which both &quot;map&quot; and &quot;grep&quot; derive. That is, we could implement those two functions as:</p>

<pre> sub map (&amp;@) {
   my $coderef = shift;
   my @list = @{shift @_};
   return gather {
      take $coderef-&gt;($_) for (@list)
   };
 }
 sub grep (&amp;@) {
   my $coderef = shift;
   my @list = @{shift @_};
   return gather {
      do { take $_ if $coderef-&gt;($_) } for @list
   };
 }
</pre>
<p>A &quot;gather&quot; is also a very handy way of short-circuiting the construction of a list. For example, suppose we wanted to generate a single sorted list of lines from two sorted files, but only up to the first line they have in common. We could gather the lines like this:</p>

<pre> my @merged_diff = gather {
    my $a = &lt;$fh_a&gt;;
    my $b = &lt;$fh_b&gt;;
    while (1) {
       if ( defined $a &amp;&amp; defined $b ) {
          if    ($a eq $b) { last }     # Duplicate means end of list
          elsif ($a lt $b) { take $a; $a = &lt;$fh_a&gt;; }
          else             { take $b; $b = &lt;$fh_b&gt;; }
       }
       elsif (defined $a)  { take $a; $a = &lt;$fh_a&gt;; }
       elsif (defined $b)  { take $b; $b = &lt;$fh_b&gt;; }
       else                { last }
    }
 }
</pre>
<p>If you like it really short, you can also &quot;gather&quot;/&quot;take&quot; $_ magically:</p>
<p>my @numbers_with_two = gather { <br/> for (1..20) { <br/> take if /2/ <br/> } }; # @numbers_with_two contains 2, 12, 20</p>
<p>Be aware that $_ in Perl5 is a global variable rather than the current topic like in Perl6.</p> <h2>HISTORY</h2>
<p>This module was forked from Damian Conway's Perl6::Gather for a few reasons.</p>
<dl> 
<dt>to avoid the slightly incendiary name</dt> 
 
<dt>to avoid the use of the Perl6::Exporter</dt> 
 
<dt>~ doesn't overload to mean string context</dt> 

</dl> <h2>BUGS AND IRRITATIONS</h2>
<p>It would be nice to be able to code the default case as:</p>

<pre> my @odds = gather {
    for (@data) {
       take if $_ % 2;
       take to_num($_) if /(?:one|three|five|nine)\z/;
    }
 } or (1,3,5,7,9);
</pre>
<p>but Perl 5's &quot;or&quot; imposes a scalar context on its left argument. This is arguably a bug and definitely an irritation.</p> <h2>AUTHORS</h2>
<ul> <li>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</li> <li>Damian Conway</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
