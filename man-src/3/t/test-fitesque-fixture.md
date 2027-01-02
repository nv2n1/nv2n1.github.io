---
title: "Test::FITesque::Fixture(3)"
name: "test-fitesque-fixture"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fitesque-fixture/"
description: "Test::FITesque::Fixture – Abstract calls for fixtures"
---

<p>Test::FITesque::Fixture – Abstract calls for fixtures</p> <h2>SYNOPSIS</h2>
<pre><code>  package Buddha::Fixture;
  use strict;
  use warnings;
  use base qw(Test::FITesque::Fixture);
  use Test::More qw();
  sub click_on_button : Test {
    my ($self, @args) = @_;
    ...
    ok(1);
  }
  sub open_window : Test : Plan(3) {
    my ($self, @args) = @_;
    ...
    ok(1);
    ok(2);
    ok(3);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the base class for FITesque fixtures. It provides methods for the 'Test' and 'Plan' attributes along with some utility functions for Test::FITesque::Fixture.</p>
<p>All methods for use as FITesque test methods must be marked with the 'Test' attribute.</p>
<p>The 'Plan' attribute states how many Test::More functions the FITesque test method expects to run. If a method does not have the 'Plan' attribute set, it is implied that the test method will execute one Test::More functions.</p>

<pre>  # Execute 10 Test::More functions
  sub test_method : Test : Plan(10) {
    ...  
  }
  # Just one this time
  sub test_method : Test {
    ...
  }
  # not a test method
  sub normal_method {
    ...
  }
</pre>
<p>There are also 2 methods which may require overriding. The parse_method_string method returns a coderef of the method that relates to the method string used as the first element of a FITesque test row.</p>

<pre>  # get coderef for the 'click_on_buton' method of the fixture class
  my $coderef = $fixture-&gt;parse_method_string('click on button');
</pre>
<p>The other method, 'parse_arguments' provides a hook in point to allow preprocessing on arguments to FITesque fixture test methods. This might be useful in case you want to design a domain specific language into your arguments. By default, this method just returns the arguments as is.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $fixture = Buddha::Fixture-&gt;new();
</pre>
<p>Simple constructor</p> <h3>method_test_count</h3>
<pre> my $count = $fixture-&gt;method_test_count('foo');
</pre>
<p>This returns the planned test count associated with the passed method name.</p> <h3>parse_method_string</h3>
<pre>  my $coderef = $fixture-&gt;parse_method_string('click on button');
</pre>
<p>This method takes a string of text and attempts to return a coderef of a method within the fixture class.</p> <h3>parse_arguments</h3>
<pre>  my @arguments = $fixture-&gt;parse_arguments(qw(one two three));
</pre>
<p>This method provides a way to preprocess arguments for methods before they are run.</p> <h2>AUTHORS</h2>
<p>Scott McWhirter, &quot;&lt;konobi@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Scott McWhirter, all rights reserved.</p>
<p>This program is released under the following license: BSD. Please see the LICENSE file included in this distribution for details.</p>
