---
title: "Moose::Autobox::Code(3)"
name: "moose-autobox-code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-code/"
description: "Moose::Autobox::Code – the Code role"
---

<p>Moose::Autobox::Code – the Code role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  my $adder = sub { $_[0] + $_[1] };
  my $add_2 = $adder-&gt;curry(2);
  $add_2-&gt;(2); # returns 4
  # create a recursive subroutine
  # using the Y combinator
  *factorial = sub {
      my $f = shift;
      sub {
          my $n = shift;
          return 1 if $n &lt; 2;
          return $n * $f-&gt;($n - 1);
      }
  }-&gt;y;
  factorial(10) # returns 3628800</code></pre><h2>DESCRIPTION</h2>
<p>This is a role to describe operations on the Code type.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;curry (@values)&quot;</dt> 
 
<dt>&quot;rcurry (@values)&quot;</dt> 
 
<dt>&quot;conjoin (\&amp;sub)&quot;</dt> 
 
<dt>&quot;disjoin (\&amp;sub)&quot;</dt> 
 
<dt>&quot;compose (@subs)&quot;</dt> 
<dd>This will take a list of @subs and compose them all into a single subroutine where the output of one sub will be the input of another.</dd> 
<dt>&quot;y&quot;</dt> 
<dd>This implements the Y combinator.</dd> 
<dt>&quot;u&quot;</dt> 
<dd>This implements the U combinator.</dd> 
<dt>&quot;meta&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://en.wikipedia.org/wiki/Fixed_point_combinator&gt;</dt> 
 
<dt>&lt;http://blade.nagaokaut.ac.jp/cgi-bin/scat.rb/ruby/ruby-talk/20469&gt;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
