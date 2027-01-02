---
title: "Class::MixinFactory::ReadMe(3)"
name: "class-mixinfactory-readme"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory-readme/"
description: "Class::MixinFactory::ReadMe – About the Mixin Class Factory"
---

<p>Class::MixinFactory::ReadMe – About the Mixin Class Factory</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MixinFactory -hasafactory;
  sub new { ... }
  sub foo { return "Foo Bar" }
  package MyClass::Logging;
  sub foo { warn "Calling foo"; (shift)-&gt;NEXT('foo', @_) }
  package MyClass::UpperCase;
  sub foo { uc( (shift)-&gt;NEXT('foo', @_) ) }
  package main;
  my $class = MyClass-&gt;class( 'Logging', 'UpperCase' );
  print $class-&gt;new()-&gt;foo(); 
  # Calls MyClass::Logging::foo, MyClass::UpperCase::foo, MyClass::foo</code></pre><h2>ABSTRACT</h2>
<p>This distribution facilitates the run-time generation of classes which inherit from a base class and some optional selection of mixin classes.</p>
<p>A factory is provided to generate the mixed classes with multiple inheritance. A NEXT method allows method redispatch up the inheritance chain.</p> <h2>MOTIVATION</h2> <h3>The Challenge</h3>
<p>When developing an object class that will be used by different people for different purposes, I find myself drawn to solutions in which a minimal base class provides the shared behavior they all need, and a collection of subclasses provides layers of additional functionality.</p>
<p>For example, consider a text templating framework, which might be separated into several elements:</p>
<ul> <li>a base class, which provides methods to convert marked-up text into runnable code,</li> <li>an extension which enhances security by running the code in a Safe compartment,</li> <li>an extension which feeds output through an HTML-escaping filter, and</li> <li>an extension which records internal profiling data for benchmarking purposes.</li>
</ul>
<p>(See Text::MicroMason for an example of this design.)</p> <h3>A Bad Approach</h3>
<p>A naive implementation of this might use a subclass for each behaviour, and look like the following:</p>

<pre>                    +---------+
                    |   Base  |
                    +---------+
                         |
       +-----------------+-----------------+
       v                 v                 v
  +---------+       +---------+       +---------+
  |Benchmark|       |  Filter |       |   Safe  | @ISA=qw(Base)
  +---------+       +---------+       +---------+
</pre>
<p>The well-known problem with this implementation appears when you want to combine several features:</p>

<pre>                    +---------+
                    |   Base  |
                    +---------+
                         |
       +-----------------+-----------------+
       v                 v                 v
  +---------+       +---------+       +---------+
  |Benchmark|       |  Filter |       |   Safe  | @ISA=qw(Base)
  +---------+       +---------+       +---------+
                         |                 |
                         +--------+--------+
                                  v
                           +-------------+
                           | Safe_Filter | @ISA=qw(Filter Safe)
                           +-------------+
</pre>
<p>This is the dreaded &quot;diamond inheritance&quot; problem: if Base provides a <b>compile()</b> method, which Filter and Safe each override to perform additional actions before or after calling <b>SUPER::compile()</b>, how can we ensure they are all called in the correct sequence?</p> <h3>A Good Approach</h3>
<p>The standard software engineering solution is to replace the use of inheritance with decomposition into several different classes of objects, which then cooperate through decoration and delegation; for example, using separate classes for a resolver, a lexer, a parser, a compiler, and an output channel. (See HTML::Mason for an example of this design.)</p>
<p>Indeed, composition is an underutilized design technique, and there are many times when inheritance is not the best tool to use. But of course, in Perl there's more than one way to solve this problem, one of which is facilitated by this distribution.</p> <h3>A Different Approach</h3>
<p>We can rearrange our class hierarchy to avoid diamond inheritance by using a base and a collection of mixin classes, which don't directly inherit from the base class:</p>

<pre>  +---------+       +---------+       +---------+       +---------+
  |Benchmark|       |  Filter |       |   Safe  |       |   Base  | 
  +---------+       +---------+       +---------+       +---------+
                         |                 |                 |
                         +-----------------+-----------------+
                                           v
                                    +-------------+
                                    | Safe_Filter | @ISA=qw(Filter 
                                    +-------------+     Safe Base)
</pre>
<p>However, in this condition our mixin classes can't call SUPER methods at all! Instead, another redispatch mechanism is needed, one that is able to back-track through the inheritance tree and explore other branches. (See NEXT for such an implementation.)</p>
<p>The order in which mixins are stacked is significant, so the caller does need to have some understanding of how their behaviors interact. For example, you'd typically want to ensure that the Benchmarking mixin was the first in the chain, so that it could time everything later in the sequence.</p> <h3>This Distribution</h3>
<p>The Class::MixinFactory distribution provides several elements to facilitate this kind of dynamic mixin architecture. The top level package is just a facade that loads the other necessary classes and provides a few import options for compile-time convenience. (See Class::MixinFactory.)</p>
<p>To generate an object with some combination of mixins, you first use a mixin factory to generate a mixed class. If a class with that combination of classes has already been created, it is reused. You can add a factory method to your base class, create a separate factory object, or inherit to produce a factory class. (See Class::MixinFactory::Factory.)</p>
<p>To allow mixin classes to redispatch to subsequent classes, all mixed classes also inherit from a class which provides a <b>NEXT()</b> method. (If you would prefer, your mixin class can alternately use the AUTOLOAD solution provided by the NEXT::ACTUAL module from CPAN, or any other equivalent re-dispatch mechanism.) (See Class::MixinFactory::NEXT.)</p> <h2>RELATED MODULES</h2>
<p>There are number of other modules on CPAN that also support mixins, method importing, or run-time multiple inheritance, while others don't use mixins but are addressing a similar area of concern.</p>
<ul> <li>The mixin, Class::Mixin, and Spiffy modules support mixin classes but don't have a configurable factory object or support run-time mixin selection.</li> <li>The Class::Mix and Class::Mutator modules provide run-time class generation with multiple inheritance, but don't provide a configurable factory object or a redispatch technique.</li> <li>The Class::Factory module has a factory interface, but doesn't support multiple inheritance.</li> <li>The NEXT module provides a backtracking equivalent to SUPER similar to the NEXT method included here, but uses AUTOLOAD rather than a universal method.</li> <li>The Class::Delegate and other modules support decoration to address this problem via decomposition.</li> <li>The Class::Role, Class::Roles and Class::Trait modules support composing shared behaviors into your class.</li>
</ul> <h2>VERSION</h2>
<p>This is version 0.92.</p>
<p>Elements of the interface remain open to change.</p> <h2>BUGS</h2>
<p>This module is new and relatively untested.</p>
<p>Please report any problems you encounter to the author at the below address.</p> <h2>INSTALLATION</h2>
<p>This module should work with any version of Perl 5, without platform dependencies or additional modules beyond the core distribution.</p>
<p>You should be able to install this module using the CPAN shell interface:</p>

<pre>  perl -MCPAN -e 'install Class::MixinFactory'
</pre>
<p>Alternately, you may retrieve this package from CPAN (&quot;http://search.cpan.org/~evo/&quot;) or from the author's site (&quot;http://www.evoscript.org/Class-MixinFactory&quot;).</p>
<p>After downloading the distribution, follow the normal procedure to unpack and install it, using the commands shown below or their local equivalents on your system:</p>

<pre>  tar xzf Class-MixinFactory-*.tar.gz
  cd Class-MixinFactory-*
  perl Makefile.PL
  make test &amp;&amp; sudo make install
</pre> <h2>SUPPORT</h2>
<p>If you have questions or feedback about this module, please feel free to contact the author at the below address. Although there is no formal support program, I do attempt to answer email promptly.</p>
<p>I would be particularly interested in any suggestions towards improving the documentation, correcting any Perl-version or platform dependencies, as well as general feedback and suggested additions.</p>
<p>Bug reports that contain a failing test case are greatly appreciated, and suggested patches will be promptly considered for inclusion in future releases.</p>
<p>To report bugs via the CPAN web tracking system, go to &quot;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Class-MixinFactory&quot; or send mail to &quot;Dist=Class-MixinFactory#rt.cpan.org&quot;, replacing &quot;#&quot; with &quot;@&quot;.</p>
<p>If you've found this module useful or have feedback about your experience with it, consider sharing your opinion with other Perl users by posting your comment to CPAN's ratings system (&quot;http://cpanratings.perl.org/rate/?distribution=Class-MixinFactory&quot;).</p>
<p>For more general discussion, you may wish to post a message on PerlMonks (&quot;http://perlmonks.org/?node=Seekers%20of%20Perl%20Wisdom&quot;) or on the comp.lang.perl.misc newsgroup (&quot;http://groups.google.com/groups?group=comp.lang.perl.misc&quot;).</p> <h2>AUTHOR</h2>
<p>Developed by Matthew Simon Cavalletto at Evolution Softworks. You may contact the author directly at &quot;evo#cpan.org&quot; or &quot;simonm#cavalletto.org&quot;, replacing &quot;#&quot; with &quot;@&quot;.</p>
<p>Custom development and technical consulting are available at &quot;www.evolutionsoftworks.com&quot;. More free Perl software is available at &quot;www.evoscript.org&quot;.</p> <h2>THANKS</h2>
<p>My sincere thanks to the Perl Monks community for their feedback on earlier versions of this commentary.</p>

<pre>  http://perlmonks.org/index.pl?node_id=398061
  http://perlmonks.org/index.pl?node_id=399040
</pre> <h2>LICENSE</h2>
<p>Copyright 2004 Matthew Simon Cavalletto.</p>
<p>You may use, modify, and distribute this software under the same terms as Perl.</p>
