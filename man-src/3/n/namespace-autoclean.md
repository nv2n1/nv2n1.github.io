---
title: "namespace::autoclean(3)"
name: "namespace-autoclean"
section: "3"
letter: "n"
url: "/docs/linux/man/3-namespace-autoclean/"
description: "namespace::autoclean – Keep imports out of your namespace"
---

<p>namespace::autoclean – Keep imports out of your namespace</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use namespace::autoclean;
    use Some::Package qw/imported_function/;
    sub bar { imported_function('stuff') }
    # later on:
    Foo-&gt;bar;               # works
    Foo-&gt;imported_function; # will fail. imported_function got cleaned after compilation</code></pre><h2>DESCRIPTION</h2>
<p>When you import a function into a Perl package, it will naturally also be available as a method.</p>
<p>The &quot;namespace::autoclean&quot; pragma will remove all imported symbols at the end of the current package's compile cycle. Functions called in the package itself will still be bound by their name, but they won't show up as methods on your class or instances.</p>
<p>This module is very similar to namespace::clean, except it will clean all imported functions, no matter if you imported them before or after you &quot;use&quot;d the pragma. It will also not touch anything that looks like a method.</p>
<p>If you're writing an exporter and you want to clean up after yourself (and your peers), you can use the &quot;-cleanee&quot; switch to specify what package to clean:</p>

<pre>  package My::MooseX::namespace::autoclean;
  use strict;
  use namespace::autoclean (); # no cleanup, just load
  sub import {
      namespace::autoclean-&gt;import(
        -cleanee =&gt; scalar(caller),
      );
  }
</pre> <h2>WHAT IS AND ISN'T CLEANED</h2>
<p>&quot;namespace::autoclean&quot; will leave behind anything that it deems a method. For Moose classes, this the based on the &quot;get_method_list&quot; method on from the Class::MOP::Class. For non-Moose classes, anything defined within the package will be identified as a method. This should match Moose's definition of a method. Additionally, the magic subs installed by overload will not be cleaned.</p> <h2>PARAMETERS</h2> <h3>-also =&gt; [ ITEM | REGEX | SUB, .. ]</h3> <h3>-also =&gt; ITEM</h3> <h3>-also =&gt; REGEX</h3> <h3>-also =&gt; SUB</h3>
<p>Sometimes you don't want to clean imports only, but also helper functions you're using in your methods. The &quot;-also&quot; switch can be used to declare a list of functions that should be removed additional to any imports:</p>

<pre>    use namespace::autoclean -also =&gt; ['some_function', 'another_function'];
</pre>
<p>If only one function needs to be additionally cleaned the &quot;-also&quot; switch also accepts a plain string:</p>

<pre>    use namespace::autoclean -also =&gt; 'some_function';
</pre>
<p>In some situations, you may wish for a more <i>powerful</i> cleaning solution.</p>
<p>The &quot;-also&quot; switch can take a Regex or a CodeRef to match against local function names to clean.</p>

<pre>    use namespace::autoclean -also =&gt; qr/^_/
    use namespace::autoclean -also =&gt; sub { $_ =~ m{^_} };
    use namespace::autoclean -also =&gt; [qr/^_/ , qr/^hidden_/ ];
    use namespace::autoclean -also =&gt; [sub { $_ =~ m/^_/ or $_ =~ m/^hidden/ }, sub { uc($_) == $_ } ];
</pre> <h3>-except =&gt; [ ITEM | REGEX | SUB, .. ]</h3> <h3>-except =&gt; ITEM</h3> <h3>-except =&gt; REGEX</h3> <h3>-except =&gt; SUB</h3>
<p>This takes exactly the same options as &quot;-also&quot; except that anything this matches will <i>not</i> be cleaned.</p> <h2>CAVEATS</h2>
<p>When used with Moo classes, the heuristic used to check for methods won't work correctly for methods from roles consumed at compile time.</p>

<pre>  package My::Class;
  use Moo;
  use namespace::autoclean;
  # Bad, any consumed methods will be cleaned
  BEGIN { with 'Some::Role' }
  # Good, methods from role will be maintained
  with 'Some::Role';
</pre>
<p>Additionally, method detection may not work properly in Mouse classes in perls earlier than 5.10.</p> <h2>SEE ALSO</h2>
<ul> <li>namespace::clean</li> <li>B::Hooks::EndOfScope</li> <li>namespace::sweep</li> <li>Sub::Exporter::ForMethods</li> <li>Sub::Name</li> <li>Sub::Install</li> <li>Test::CleanNamespaces</li> <li>Dist::Zilla::Plugin::Test::CleanNamespaces</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=namespace-autoclean&gt; (or bug-namespace-autoclean@rt.cpan.org &lt;mailto:bug-namespace-autoclean@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Shawn M Moore &lt;cpan@sartak.org&gt;</li> <li>Felix Ostmann &lt;sadrak@cpan.org&gt;</li> <li>Andrew Rodland &lt;arodland@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
