---
title: "asa(3)"
name: "asa"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asa/"
description: "asa – Lets your class/object say it works like something else"
---

<p>asa – Lets your class/object say it works like something else</p> <h2>VERSION</h2>
<p>version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>  #########################################
  # Your Code
  
  package My::WereDuck;
  
  use base 'My::Lycanthrope';
  use asa  'Duck';
  
  sub quack {
      return "Hi! errr... Quack!";
  }
  
  ################################################
  # Their Code
  
  sub strangle {
      my $duck = shift;
      unless ( $duck-&gt;isa('Duck') ) {
          die "We only strangle ducks";
      }
      print "Farmer Joe wrings the duck's neck\n";
      print "Said the duck, '" . $duck-&gt;quack . "'\n";
      print "We ate well that night.\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Perl 5 doesn't natively support Java-style interfaces, and it doesn't support Perl 6 style roles either.</p>
<p>You can get both of these things in half a dozen different ways via various CPAN modules, but they usually require that you buy into &quot;their way&quot; of implementing your code.</p>
<p>Other have turned to &quot;duck typing&quot;.</p>
<p>This is, for the most part, a fairly naive check that says &quot;can you do this method&quot;, under the &quot;if it looks like a duck, and quacks like a duck, then it must be a duck&quot;.</p>
<p>It assumes that if you have a &quot;-&gt;quack&quot; method, then they will treat you as a duck, because doing things like adding &quot;Duck&quot; to your @ISA array means you are also forced to take their implementation.</p>
<p>There is, of course, a better way.</p>
<p>For better or worse, Perl's &quot;-&gt;isa&quot; functionality to determine if something is or is not a particular class/object is defined as a <b>method</b>, not a function, and so that means that as well as adding something to you @ISA array, so that Perl's &quot;UNIVERSAL::isa&quot; method can work with it, you are also allowed to simply overload your own &quot;isa&quot; method and answer directly whether or not you are something.</p>
<p>The simplest form of the idiom looks like this.</p>

<pre>  sub isa {
      return 1 if $_[1] eq 'Duck';
      shift-&gt;SUPER::isa(@_);
  }
</pre>
<p>This reads &quot;Check my type as normal, but if anyone wants to know if I'm a duck, then tell them yes&quot;.</p>
<p>Now, there are a few people that have argued that this is &quot;lying&quot; about your class, but this argument is based on the idea that @ISA is somehow more &quot;real&quot; than using the method directly.</p>
<p>It also assumes that what you advertise you implement needs to be in sync with the method resolution for any given function. But in the best and cleanest implementation of code, the API is orthogonal (although most often related) to the implementation.</p>
<p>And although @ISA is about implementation <b>and</b> API, overloading &quot;isa&quot; to let you change your API is not at all bad when seen in this light.</p> <h3>What does asa.pm do?</h3>
<p>Much as base provides convenient syntactic sugar for loading your parent class and setting @ISA, this pragma will provide convenient syntactic sugar for creating your own custom overloaded isa functions.</p>
<p>Beyond just the idiom above, it implements various workarounds for some edge cases, so you don't have to, and allows clear separation of concerns.</p>
<p>You should just be able to use it, and if something ever goes wrong, then it's my fault, and I'll fix it.</p> <h3>What doesn't asa.pm do?</h3>
<p>In Perl, highly robust introspection is <b>really</b> hard. Which is why most modules that provide some level of interface functionality require you to explicitly define them in multiple classes, and start to tread on your toes.</p>
<p>This class does <b>not</b> do any strict enforcement of interfaces. 90% of the time, what you want to do, and the methods you need to implement, are going to be pretty obvious, so it's your fault if you don't provide them.</p>
<p>But at least this way, you can implement them however you like, and &quot;asa&quot; will just take care of the details of safely telling everyone else you are a duck :)</p> <h3>What if a Duck method clashes with a My::Package method?</h3>
<p>Unlike Perl 6, which implements a concept called &quot;multi-methods&quot;, Perl 5 does not have a native approach to solving the problem of &quot;API collision&quot;.</p>
<p>Originally from the Java/C++ world, the problem of overcoming language API limitations can be done through the use of one of several &quot;design patterns&quot;.</p>
<p>For you, the victim of API collision, you might be interested in the &quot;Adapter&quot; pattern.</p>
<p>For more information on implementing the Adapter pattern in Perl, see Class::Adapter, which provides a veritable toolkit for creating an implementation of the Adapter pattern which can solve your problem.</p> <h2>SEE ALSO</h2>
<p>&lt;http://ali.as/&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=asa&gt; (or bug-asa@rt.cpan.org &lt;mailto:bug-asa@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy, &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
