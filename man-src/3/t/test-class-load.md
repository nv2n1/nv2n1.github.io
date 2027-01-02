---
title: "Test::Class::Load(3)"
name: "test-class-load"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-class-load/"
description: "Test::Class::Load – Load \"Test::Class\" classes automatically."
---

<p>Test::Class::Load – Load &quot;Test::Class&quot; classes automatically.</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>SYNOPSIS</h2>
<pre><code> use Test::Class::Load qw(t/tests t/lib);
 Test::Class-&gt;runtests;</code></pre><h2>EXPORT</h2>
<p>None.</p> <h2>DESCRIPTION</h2>
<p>&quot;Test::Class&quot; typically uses a helper script to load the test classes. It often looks something like this:</p>

<pre> #!/usr/bin/perl -T
 use strict;
 use warnings;
 use lib 't/tests';
 use MyTest::Foo;
 use MyTest::Foo::Bar;
 use MyTest::Foo::Baz;
 Test::Class-&gt;runtests;
</pre>
<p>This causes a problem, though. When you're writing a test class, it's easy to forget to add it to the helper script. Then you run your huge test suite and see that all tests pass, even though you don't notice that it didn't run your new test class. Or you delete a test class and you forget to remove it from the helper script.</p>
<p>&quot;Test::Class::Load&quot; automatically finds and loads your test classes for you. There is no longer a need to list them individually.</p> <h2>BASIC USAGE</h2>
<p>Using &quot;Test::Class::Load&quot; is as simple as this:</p>

<pre> #!/usr/bin/perl -T
 use strict;
 use warnings;
 use Test::Class::Load 't/tests';
 Test::Class-&gt;runtests;
</pre>
<p>That will search through all files in the &quot;t/tests&quot; directory and automatically load anything which ends in &quot;.pm&quot;. You should only put test classes in those directories.</p>
<p>If you have test classes in more than one directory, that's OK. Just list all of them in the import list.</p>

<pre> use Test::Class::Load qw&lt;
   t/customer
   t/order
   t/inventory
 &gt;;
 Test::Class-&gt;runtests;
</pre> <h2>ADVANCED USAGE</h2>
<p>Here's some examples of advanced usage of &quot;Test::Class::Load&quot;.</p> <h3>FILTER LOADED CLASSES</h3>
<p>You can redefine the filtering criteria, that is, decide what classes are picked up and what others are not. You do this simply by subclassing &quot;Test::Class::Load&quot; overriding the &quot;is_test_class()&quot; method. You might want to do this to only load modules which inherit from &quot;Test::Class&quot;, or anything else for that matter.</p>
<dl> 
<dt><b>is_test_class</b></dt> 
<dd> <pre>  $is_test_class = $class-&gt;is_test_class( $file, $directory )
    </pre> <p>Returns true if $file in $directory should be considered a test class and be loaded by Test::Class::Load. The default filter simply returns true if $file ends with &quot;.pm&quot;</p> </dd>
</dl>
<p>For example:</p>

<pre>  use strict;
  use warnings;
  package My::Loader;
  use base qw( Test::Class::Load );
  # Overriding this selects what test classes
  # are considered by T::C::Load
  sub is_test_class {
      my ( $class, $file, $dir ) = @_;
      # return unless it's a .pm (the default)
      return unless $class-&gt;SUPER::is_test_class( $file, $dir );
      # and only allow .pm files with &quot;Good&quot; in their filename
      return $file =~ m{Good};
  }
  1;
</pre> <h3>CUSTOMIZING TEST RUNS</h3>
<p>One problem with this style of testing is that you run <i>all</i> of the tests every time you need to test something. If you want to run only one test class, it's problematic. The easy way to do this is to change your helper script by deleting the &quot;runtests&quot; call:</p>

<pre> #!/usr/bin/perl -T
 use strict;
 use warnings;
 use Test::Class::Load 't/tests';
</pre>
<p>Then, just make sure that all of your test classes inherit from your own base class which runs the tests for you. It might looks something like this:</p>

<pre> package My::Test::Class;
 use strict;
 use warnings;
 use base 'Test::Class';
 INIT { Test::Class-&gt;runtests } # here's the magic!
 1;
</pre>
<p>Then you can run an individual test class by using the &quot;prove&quot; utility, tell it the directory of the test classes and the name of the test package you wish to run:</p>

<pre> prove -lv -It/tests Some::Test::Class
</pre>
<p>You can even automate this by binding it to a key in &quot;vim&quot;:</p>

<pre> noremap ,t  :!prove -lv -It/tests %&lt;CR&gt;
</pre>
<p>Then you can just type &quot;,t&quot; ('comma', 'tee') and it will run the tests for your test class or the tests for your test script (if you're using a traditional &quot;Test::More&quot; style script).</p>
<p>Of course, you can still run your helper script with &quot;prove&quot;, &quot;make test&quot; or &quot;./Build test&quot; to run all of your test classes.</p>
<p>If you do that, you'll have to make sure that the &quot;-I&quot; switches point to your test class directories.</p> <h2>SECURITY</h2>
<p>&quot;Test::Class::Load&quot; is taint safe. Because we're reading the class names from the directory structure, they're marked as tainted when running under taint mode. We use the following ultra-paranoid bit of code to untaint them. Please file a bug report if this is too restrictive.</p>

<pre> my ($package) = $_package =~ /^([[:word:]]+(?:::[[:word:]]+)*)$/;
</pre> <h2>SUPPORT</h2>
<p>See Test::Class</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid@cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to David Wheeler for the idea and Adrian Howard for &quot;Test::Class&quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
