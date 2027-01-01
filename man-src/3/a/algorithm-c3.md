---
title: "Algorithm::C3(3)"
name: "algorithm-c3"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-c3/"
description: "Algorithm::C3 – A module for merging hierarchies using the C3 algorithm"
---

<p>Algorithm::C3 – A module for merging hierarchies using the C3 algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::C3;
  # merging a classic diamond
  # inheritance graph like this:
  #
  #    &lt;A&gt;
  #   /   \
  # &lt;B&gt;   &lt;C&gt;
  #   \   /
  #    &lt;D&gt;
  my @merged = Algorithm::C3::merge(
      'D',
      sub {
          # extract the ISA array
          # from the package
          no strict 'refs';
          @{$_[0] . '::ISA'};
      }
  );
  print join ", " =&gt; @merged; # prints D, B, C, A</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the C3 algorithm. I have broken this out into it's own module because I found myself copying and pasting it way too often for various needs. Most of the uses I have for C3 revolve around class building and metamodels, but it could also be used for things like dependency resolution as well since it tends to do such a nice job of preserving local precedence orderings.</p>
<p>Below is a brief explanation of C3 taken from the Class::C3 module. For more detailed information, see the &quot;SEE ALSO&quot; section and the links there.</p> <h3>What is C3?</h3>
<p>C3 is the name of an algorithm which aims to provide a sane method resolution order under multiple inheritance. It was first introduced in the language Dylan (see links in the &quot;SEE ALSO&quot; section), and then later adopted as the preferred MRO (Method Resolution Order) for the new-style classes in Python 2.3. Most recently it has been adopted as the 'canonical' MRO for Perl 6 classes, and the default MRO for Parrot objects as well.</p> <h3>How does C3 work.</h3>
<p>C3 works by always preserving local precedence ordering. This essentially means that no class will appear before any of it's subclasses. Take the classic diamond inheritance pattern for instance:</p>

<pre>     &lt;A&gt;
    /   \
  &lt;B&gt;   &lt;C&gt;
    \   /
     &lt;D&gt;
</pre>
<p>The standard Perl 5 MRO would be (D, B, A, C). The result being that <b>A</b> appears before <b>C</b>, even though <b>C</b> is the subclass of <b>A</b>. The C3 MRO algorithm however, produces the following MRO (D, B, C, A), which does not have this same issue.</p>
<p>This example is fairly trivial, for more complex examples and a deeper explanation, see the links in the &quot;SEE ALSO&quot; section.</p> <h2>FUNCTION</h2>
<dl> 
<dt><b>merge ($root, </b><b>$func_to_fetch_parent</b><b>, </b><b>$cache</b><b>)</b></dt> 
<dd>This takes a $root node, which can be anything really it is up to you. Then it takes a $func_to_fetch_parent which can be either a CODE reference (see SYNOPSIS above for an example), or a string containing a method name to be called on all the items being linearized. An example of how this might look is below:  <pre>  {
      package A;
      sub supers {
          no strict 'refs';
          @{$_[0] . '::ISA'};
      }
      package C;
      our @ISA = ('A');
      package B;
      our @ISA = ('A');
      package D;
      our @ISA = ('B', 'C');
  }
  print join &quot;, &quot; =&gt; Algorithm::C3::merge('D', 'supers');
    </pre> <p>The purpose of $func_to_fetch_parent is to provide a way for &quot;merge&quot; to extract the parents of $root. This is needed for C3 to be able to do it's work.</p> <p>The $cache parameter is an entirely optional performance measure, and should not change behavior.</p> <p>If supplied, it should be a hashref that merge can use as a private cache between runs to speed things up. Generally speaking, if you will be calling merge many times on related things, and the parent fetching function will return constant results given the same arguments during all of these calls, you can and should reuse the same shared cache hash for all of the calls. Example:</p>  <pre>  sub do_some_merging {
      my %merge_cache;
      my @foo_mro = Algorithm::C3::Merge('Foo', \&amp;get_supers, \%merge_cache);
      my @bar_mro = Algorithm::C3::Merge('Bar', \&amp;get_supers, \%merge_cache);
      my @baz_mro = Algorithm::C3::Merge('Baz', \&amp;get_supers, \%merge_cache);
      my @quux_mro = Algorithm::C3::Merge('Quux', \&amp;get_supers, \%merge_cache);
      # ...
  }
    </pre> </dd>
</dl> <h2>CODE COVERAGE</h2>
<p>I use <b>Devel::Cover</b> to test the code coverage of my tests, below is the <b>Devel::Cover</b> report on this module's test suite.</p>

<pre> ------------------------ ------ ------ ------ ------ ------ ------ ------
 File                       stmt   bran   cond    sub    pod   time  total
 ------------------------ ------ ------ ------ ------ ------ ------ ------
 Algorithm/C3.pm           100.0  100.0  100.0  100.0  100.0  100.0  100.0
 ------------------------ ------ ------ ------ ------ ------ ------ ------
 Total                     100.0  100.0  100.0  100.0  100.0  100.0  100.0
 ------------------------ ------ ------ ------ ------ ------ ------ ------
</pre> <h2>SEE ALSO</h2> <h3>The original Dylan paper</h3>
<dl> 
<dt>&lt;http://www.webcom.com/haahr/dylan/linearization-oopsla96.html&gt;</dt> 

</dl> <h3>The prototype Perl 6 Object Model uses C3</h3>
<dl> 
<dt>&lt;http://svn.openfoundry.org/pugs/perl5/Perl6-MetaModel/&gt;</dt> 

</dl> <h3>Parrot now uses C3</h3>
<dl> 
<dt>&lt;http://aspn.activestate.com/ASPN/Mail/Message/perl6-internals/2746631&gt;</dt> 
 
<dt>&lt;http://use.perl.org/~autrijus/journal/25768&gt;</dt> 

</dl> <h3>Python 2.3 MRO related links</h3>
<dl> 
<dt>&lt;http://www.python.org/2.3/mro.html&gt;</dt> 
 
<dt>&lt;http://www.python.org/2.2.2/descrintro.html#mro&gt;</dt> 

</dl> <h3>C3 for TinyCLOS</h3>
<dl> 
<dt>&lt;http://www.call-with-current-continuation.org/eggs/c3.html&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<p>Stevan Little, &lt;stevan@iinteractive.com&gt;</p>
<p>Brandon L. Black, &lt;blblack@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
