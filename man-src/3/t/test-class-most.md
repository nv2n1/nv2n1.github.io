---
title: "Test::Class::Most(3)"
name: "test-class-most"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-class-most/"
description: "Test::Class::Most – Test Classes the easy way"
---

<p>Test::Class::Most – Test Classes the easy way</p> <h2>VERSION</h2>
<p>Version 0.08</p> <h2>SYNOPSIS</h2>
<p>Instead of this:</p><pre><code>    use strict;
    use warnings;
    use Test::Exception 0.88;
    use Test::Differences 0.500;
    use Test::Deep 0.106;
    use Test::Warn 0.11;
    use Test::More 0.88;
    use parent 'My::Test::Class';
    sub some_test : Tests { ... }</code></pre><p>You type this:</p><pre><code>    use Test::Class::Most parent =&gt; 'My::Test::Class';
    sub some_test : Tests { ... }</code></pre><h2>DESCRIPTION</h2>
<p>When people write test classes with the excellent &quot;Test::Class&quot;, you often see the following at the top of the code:</p>

<pre>  package Some::Test::Class;
  use strict;
  use warnings;
  use base 'My::Test::Class';
  use Test::More;
  use Test::Exception;
  # and then the tests ...
</pre>
<p>That's a lot of boilerplate and I don't like boilerplate. So now you can do this:</p>

<pre>  use Test::Class::Most parent =&gt; 'My::Test::Class';
</pre>
<p>That automatically imports strict and warnings for you. It also gives you all of the testing goodness from Test::Most.</p> <h2>CREATING YOUR OWN BASE CLASS</h2>
<p>You probably want to create your own base class for testing. To do this, simply specify no import list:</p>

<pre>  package My::Test::Class;
  use Test::Class::Most; # we now inherit from Test::Class
  INIT { Test::Class-&gt;runtests }
  1;
</pre>
<p>And then your other classes inherit as normal (well, the way we do it):</p>

<pre>  package Tests::For::Foo;
  use Test::Class::Most parent =&gt; 'My::Test::Class';
</pre>
<p>And you can inherit from those other classes, too:</p>

<pre>  package Tests::For::Foo::Child;
  use Test::Class::Most parent =&gt; 'Tests::For::Foo';
</pre>
<p>Of course, it's quite possible that you're a fan of multiple inheritance, so you can do that, too (I was <i>soooooo</i> tempted to not allow this, but I figured I shouldn't force too many of my personal beliefs on you):</p>

<pre> package Tests::For::ISuckAtOO;
 use Test::Class::Most parent =&gt; [qw/
    Tests::For::Foo
    Tests::For::Bar
    Some::Other::Class::For::Increased::Stupidity
 /];
</pre>
<p>As a side note, it's recommended that even if you don't need test control methods in your base class, put stubs in there:</p>

<pre>  package My::Test::Class;
  use Test::Class::Most; # we now inherit from Test::Class
  INIT { Test::Class-&gt;runtests }
  sub startup  : Tests(startup)  {}
  sub setup    : Tests(setup)    {}
  sub teardown : Tests(teardown) {}
  sub shutdown : Tests(shutdown) {}
  1;
</pre>
<p>This allows developers to <i>always</i> be able to safely call parent test control methods rather than wonder if they are there:</p>

<pre>  package Tests::For::Customer;
  use Test::Class::Most parent =&gt; 'My::Test::Class';
  sub setup : Tests(setup) {
    my $test = shift;
    $test-&gt;next::method; # safe due to stub in base class
    ...
  }
</pre> <h2>ATTRIBUTES</h2>
<p>You can also specify &quot;attributes&quot; which are merely very simple getter/setters.</p>

<pre>  use Test::Class::Most 
    parent      =&gt; 'My::Test::Class',
    attributes  =&gt; [qw/customer items/],
    is_abstract =&gt; 1;
  sub setup : Tests(setup) {
    my $test = shift;
    $test-&gt;SUPER::setup;
    $test-&gt;customer( ... );
    $test-&gt;items( ... );
  }
  sub some_tests : Tests {
    my $test     = shift;
    my $customer = $test-&gt;customer;
    ...
  }
</pre>
<p>If called with no arguments, returns the current value. If called with one argument, sets that argument as the current value. If called with more than one argument, it croaks.</p> <h2>ABSTRACT CLASSES</h2>
<p>You may pass an optional &quot;is_abstract&quot; parameter in the import list. It takes a boolean value. This value is advisory only and is not inherited. It defaults to false if not provided.</p>
<p>Sometimes you want to identify a test class as &quot;abstract&quot;. It may have a bunch of tests, but those should only run for its subclasses. You can pass &quot;&lt;is_abstract =&quot; 1&gt;&gt; in the import list. Then, to test if a given class or instance of that class is &quot;abstract&quot;:</p>

<pre> sub dont_run_in_abstract_base_class : Tests {
     my $test = shift;
     return if Test::Class::Most-&gt;is_abstract($test);
     ...
 }
</pre>
<p>Note that &quot;is_abstract&quot; is strictly <b>advisory only</b>. You are expected (required) to check the value yourself and take appropriate action.</p>
<p>We recommend adding the following method to your base class:</p>

<pre> sub is_abstract {
     my $test = shift;
     return Test::Class::Most-&gt;is_abstract($test);
 }
</pre>
<p>And later in a subclass:</p>

<pre> if ( $test-&gt;is_abstract ) { ... }
</pre> <h2>EXPORT</h2>
<p>All functions from Test::Most are automatically exported into your namespace.</p> <h2>TUTORIAL</h2>
<p>If you're not familiar with using Test::Class, please see my tutorial at:</p>
<ul> <li>&lt;http://www.modernperlbooks.com/mt/2009/03/organizing-test-suites-with-testclass.html&gt;</li> <li>&lt;http://www.modernperlbooks.com/mt/2009/03/reusing-test-code-with-testclass.html&gt;</li> <li>&lt;http://www.modernperlbooks.com/mt/2009/03/making-your-testing-life-easier.html&gt;</li> <li>&lt;http://www.modernperlbooks.com/mt/2009/03/using-test-control-methods-with-testclass.html&gt;</li> <li>&lt;http://www.modernperlbooks.com/mt/2009/03/working-with-testclass-test-suites.html&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-class-most at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Class-Most&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Class::Most
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Class-Most&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Class-Most&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Class-Most&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Class-Most/&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Test::Class <p>xUnit-style testing in Perl</p> </li> <li>Test::Most <p>The most popular CPAN test modules bundled into one module.</p> </li> <li>Modern::Perl <p>I stole this code. Thanks &quot;chromatic&quot;!</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Adrian Howard for Test::Class, Adam Kennedy for maintaining it and &quot;chromatic&quot; for Modern::Perl.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
