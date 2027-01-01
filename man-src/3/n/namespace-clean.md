---
title: "namespace::clean(3)"
name: "namespace-clean"
section: "3"
letter: "n"
url: "/docs/linux/man/3-namespace-clean/"
description: "namespace::clean – Keep imports and functions out of your namespace"
---

<p>namespace::clean – Keep imports and functions out of your namespace</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use warnings;
  use strict;
  use Carp qw(croak);   # 'croak' will be removed
  sub bar { 23 }        # 'bar' will be removed
  # remove all previously defined functions
  use namespace::clean;
  sub baz { bar() }     # 'baz' still defined, 'bar' still bound
  # begin to collection function names from here again
  no namespace::clean;
  sub quux { baz() }    # 'quux' will be removed
  # remove all functions defined after the 'no' unimport
  use namespace::clean;
  # Will print: 'No', 'No', 'Yes' and 'No'
  print +(__PACKAGE__-&gt;can('croak') ? 'Yes' : 'No'), "\n";
  print +(__PACKAGE__-&gt;can('bar')   ? 'Yes' : 'No'), "\n";
  print +(__PACKAGE__-&gt;can('baz')   ? 'Yes' : 'No'), "\n";
  print +(__PACKAGE__-&gt;can('quux')  ? 'Yes' : 'No'), "\n";
  1;</code></pre><h2>DESCRIPTION</h2> <h3>Keeping packages clean</h3>
<p>When you define a function, or import one, into a Perl package, it will naturally also be available as a method. This does not per se cause problems, but it can complicate subclassing and, for example, plugin classes that are included via multiple inheritance by loading them as base classes.</p>
<p>The &quot;namespace::clean&quot; pragma will remove all previously declared or imported symbols at the end of the current package's compile cycle. Functions called in the package itself will still be bound by their name, but they won't show up as methods on your class or instances.</p>
<p>By unimporting via &quot;no&quot; you can tell &quot;namespace::clean&quot; to start collecting functions for the next &quot;use namespace::clean;&quot; specification.</p>
<p>You can use the &quot;-except&quot; flag to tell &quot;namespace::clean&quot; that you don't want it to remove a certain function or method. A common use would be a module exporting an &quot;import&quot; method along with some functions:</p>

<pre>  use ModuleExportingImport;
  use namespace::clean -except =&gt; [qw( import )];
</pre>
<p>If you just want to &quot;-except&quot; a single sub, you can pass it directly. For more than one value you have to use an array reference.</p>
<p><i>Late binding caveat</i></p>
<p>Note that the technique used by this module relies on perl having resolved all names to actual code references during the compilation of a scope. While this is almost always what the interpreter does, there are some exceptions, notably the sort SUBNAME style of the &quot;sort&quot; built-in invocation. The following example will not work, because &quot;sort&quot; does not try to resolve the function name to an actual code reference until <b>runtime</b>.</p>

<pre> use MyApp::Utils 'my_sorter';
 use namespace::clean;
 my @sorted = sort my_sorter @list;
</pre>
<p>You need to work around this by forcing a compile-time resolution like so:</p>

<pre> use MyApp::Utils 'my_sorter';
 use namespace::clean;
 my $my_sorter_cref = \&amp;my_sorter;
 my @sorted = sort $my_sorter_cref @list;
</pre> <h3>Explicitly removing functions when your scope is compiled</h3>
<p>It is also possible to explicitly tell &quot;namespace::clean&quot; what packages to remove when the surrounding scope has finished compiling. Here is an example:</p>

<pre>  package Foo;
  use strict;
  # blessed NOT available
  sub my_class {
      use Scalar::Util qw( blessed );
      use namespace::clean qw( blessed );
      # blessed available
      return blessed shift;
  }
  # blessed NOT available
</pre> <h3>Moose</h3>
<p>When using &quot;namespace::clean&quot; together with Moose you want to keep the installed &quot;meta&quot; method. So your classes should look like:</p>

<pre>  package Foo;
  use Moose;
  use namespace::clean -except =&gt; 'meta';
  ...
</pre>
<p>Same goes for Moose::Role.</p> <h3>Cleaning other packages</h3>
<p>You can tell &quot;namespace::clean&quot; that you want to clean up another package instead of the one importing. To do this you have to pass in the &quot;-cleanee&quot; option like this:</p>

<pre>  package My::MooseX::namespace::clean;
  use strict;
  use namespace::clean (); # no cleanup, just load
  sub import {
      namespace::clean-&gt;import(
        -cleanee =&gt; scalar(caller),
        -except  =&gt; 'meta',
      );
  }
</pre>
<p>If you don't care about &quot;namespace::clean&quot;s discover-and-&quot;-except&quot; logic, and just want to remove subroutines, try &quot;clean_subroutines&quot;.</p> <h2>METHODS</h2> <h3>clean_subroutines</h3>
<p>This exposes the actual subroutine-removal logic.</p>

<pre>  namespace::clean-&gt;clean_subroutines($cleanee, qw( subA subB ));
</pre>
<p>will remove &quot;subA&quot; and &quot;subB&quot; from $cleanee. Note that this will remove the subroutines <b>immediately</b> and not wait for scope end. If you want to have this effect at a specific time (e.g. &quot;namespace::clean&quot; acts on scope compile end) it is your responsibility to make sure it runs at that time.</p> <h3>import</h3>
<p>Makes a snapshot of the current defined functions and installs a B::Hooks::EndOfScope hook in the current scope to invoke the cleanups.</p> <h3>unimport</h3>
<p>This method will be called when you do a</p>

<pre>  no namespace::clean;
</pre>
<p>It will start a new section of code that defines functions to clean up.</p> <h3>get_class_store</h3>
<p>This returns a reference to a hash in a passed package containing information about function names included and excluded from removal.</p> <h3>get_functions</h3>
<p>Takes a class as argument and returns all currently defined functions in it as a hash reference with the function name as key and a typeglob reference to the symbol as value.</p> <h2>IMPLEMENTATION DETAILS</h2>
<p>This module works through the effect that a</p>

<pre>  delete $SomePackage::{foo};
</pre>
<p>will remove the &quot;foo&quot; symbol from $SomePackage for run time lookups (e.g., method calls) but will leave the entry alive to be called by already resolved names in the package itself. &quot;namespace::clean&quot; will restore and therefor in effect keep all glob slots that aren't &quot;CODE&quot;.</p>
<p>A test file has been added to the perl core to ensure that this behaviour will be stable in future releases.</p>
<p>Just for completeness sake, if you want to remove the symbol completely, use &quot;undef&quot; instead.</p> <h2>SEE ALSO</h2>
<p>B::Hooks::EndOfScope</p> <h2>THANKS</h2>
<p>Many thanks to Matt S Trout for the inspiration on the whole idea.</p> <h2>AUTHORS</h2>
<ul> <li>Robert 'phaylon' Sedlacek &lt;rs@474.at&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Father Chrysostomos &lt;sprout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by &quot;AUTHORS&quot;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
