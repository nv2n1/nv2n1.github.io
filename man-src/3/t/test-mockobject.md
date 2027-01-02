---
title: "Test::MockObject(3)"
name: "test-mockobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockobject/"
description: "Test::MockObject – Perl extension for emulating troublesome interfaces"
---

<p>Test::MockObject – Perl extension for emulating troublesome interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::MockObject;
  my $mock = Test::MockObject-&gt;new();
  $mock-&gt;set_true( 'somemethod' );
  ok( $mock-&gt;somemethod() );
  $mock-&gt;set_true( 'veritas')
       -&gt;set_false( 'ficta' )
       -&gt;set_series( 'amicae', 'Sunny', 'Kylie', 'Bella' );</code></pre><h2>DESCRIPTION</h2>
<p>It's a simple program that doesn't use any other modules, and those are easy to test. More often, testing a program completely means faking up input to another module, trying to coax the right output from something you're not supposed to be testing anyway.</p>
<p>Testing is a lot easier when you can control the entire environment. With Test::MockObject, you can get a lot closer.</p>
<p>Test::MockObject allows you to create objects that conform to particular interfaces with very little code. You don't have to reimplement the behavior, just the input and the output.</p> <h3>IMPORTANT CAVEATS</h3>
<p>Before you go wild with your testing powers, consider three caveats:</p>
<ul> <li>It is possible to write highly detailed unit tests that pass even when your integration tests may fail. Testing the pieces individually does not excuse you from testing the whole thing together.</li> <li>In cases where you only need to mock one or two pieces of an existing module, consider Test::MockObject::Extends instead.</li> <li>If the code under testing produces strange errors about type checks, pass the &quot;-debug&quot; flag when using &quot;Test::MockObject&quot; or &quot;Test::MockObject::Extends&quot;. This will load both UNIVERSAL::isa and UNIVERSAL::can to perform additional debugging on the incorrect use of both methods from the UNIVERSAL package. (This behavior used to be active by default, but that was, however correct, probably a burden to onerous for the CPAN.)</li>
</ul> <h3>EXPORT</h3>
<p>None.</p> <h3>METHODS</h3>
<p>The most important thing a Mock Object can do is to conform sufficiently to an interface. For example, if you're testing something that relies on CGI.pm, you may find it easier to create a mock object that returns controllable results at given times than to fake query string input.</p>
<p><i>The Basics</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;new&quot; <p>Creates a new mock object. By default, this is a blessed hash. Pass a reference to bless that reference.</p>  <pre>    my $mock_array  = Test::MockObject-&gt;new( [] );
    my $mock_scalar = Test::MockObject-&gt;new( \( my $scalar ) );
    my $mock_code   = Test::MockObject-&gt;new( sub {} );
    my $mock_glob   = Test::MockObject-&gt;new( \*GLOB );
    </pre> </dd>
</dl>
<p><i>Mocking</i></p>
<p>Your mock object is nearly useless if you don't tell it what it's mocking. This is done by installing methods. You control the output of these mocked methods. In addition, any mocked method is tracked. You can tell not only what was called, but which arguments were passed. Please note that you cannot track non-mocked method calls. They will still be allowed, though Test::MockObject will <b>carp()</b> about them. This is considered a feature, though it may be possible to disable this in the future.</p>
<p>As implied in the example above, it's possible to chain these calls together. Thanks to a suggestion from the fabulous Piers Cawley (CPAN RT #1249), this feature came about in version 0.09. Shorter testing code is nice!</p>
<ul> <li>&quot;mock(<i>name</i>, <i>coderef</i> [, <i>name2</i>, <i>coderef2</i>, ...])&quot; <p>Adds one or more coderefs to the object. This allows code to call the named methods on the object. For example, this code:</p>  <pre>    my $mock = Test::MockObject-&gt;new();
    $mock-&gt;mock( 'fluorinate',
        sub { 'impurifying precious bodily fluids' } );
    print $mock-&gt;fluorinate;
    </pre> <p>will print a helpful warning message. Please note that methods are only added to a single object at a time and not the class. (There is no small similarity to the Self programming language or the Class::Prototyped module.)</p> <p>This method forms the basis for most of Test::MockObject's testing goodness.</p> <p><b>Please Note:</b> this method used to be &quot;add()&quot;. Due to its ambiguity, it now has a different spelling. For backwards compatibility purposes, <b>add()</b> is available, though version 0.07 deprecated it. It goes to some contortions to try to do what you mean, but I make few guarantees.</p> </li> <li>&quot;fake_module(<i>module name</i>), [ <i>subname</i> =&quot; <i>coderef</i>, ... ] <p><b>Note:</b> See Test::MockModule for an alternate (and better) approach.</p> <p>Lies to Perl that it has already loaded a named module. This is handy when providing a mockup of a real module if you'd like to prevent the actual module from interfering with the nice fakery. If you're mocking Regexp::English, say:</p>  <pre>    $mock-&gt;fake_module( 'Regexp::English' );
    </pre> <p>This is both a class and as an object method. Beware that this must take place before the actual module has a chance to load. Either wrap it in a BEGIN block before a use or require or place it before a &quot;use_ok()&quot; or &quot;require_ok()&quot; call.</p> <p>You can optionally add functions to the mocked module by passing them as name =&gt; coderef pairs to &quot;fake_module()&quot;. This is handy if you want to test an &quot;import()&quot;:</p>  <pre>    my $import;
    $mock-&gt;fake_module(
        'Regexp::English',
        import =&gt; sub { $import = caller }
    );
    use_ok( 'Regexp::Esperanto' );
    is( $import, 'Regexp::Esperanto',
        'Regexp::Esperanto should use() Regexp::English' );
    </pre> <p>If you use &quot;fake_module()&quot; to mock a module that already exists in memory -- one you've loaded elsewhere perhaps, but do not pass any subroutines to mock, this method will throw an exception. This is because if you call the constructor later on, you probably won't get a mock object back and you'll be confused.</p> </li> <li>&quot;fake_new(<i>module name</i>)&quot; <p><b>Note:</b> see Test::MockObject::Extends for a better alternative to this method.</p> <p>Provides a fake constructor for the given module that returns the invoking mock object. Used in conjunction with &quot;fake_module()&quot;, you can force the tested unit to work with the mock object instead.</p>  <pre>    $mock-&gt;fake_module( 'CGI' );
    $mock-&gt;fake_new( 'CGI' );
    use_ok( 'Some::Module' );
    my $s = Some::Module-&gt;new();
    is( $s-&gt;{_cgi}, $mock,
        'new() should create and store a new CGI object' );
    </pre> </li> <li>&quot;set_always(<i>name</i>, <i>value</i>)&quot; <p>Adds a method of the specified name that always returns the specified value.</p> </li> <li>&quot;set_true(<i>name_1</i>, <i>name_2</i>, ... <i>name_n</i>)&quot; <p>Adds a method of the specified name that always returns a true value. This can take a list of names.</p> </li> <li>&quot;set_false(<i>name_1</i>, <i>name_2</i>, ... <i>name_n</i>)&quot; <p>Adds a method of the specified name that always returns a false value. (Since it installs an empty subroutine, the value should be false in both scalar and list contexts.) This can take a list of names.</p> </li> <li>&quot;set_list(<i>name</i>, [ <i>item1</i>, <i>item2</i>, ... ]&quot; <p>Adds a method that always returns a given list of values. It takes some care to provide a list and not an array, if that's important to you.</p> </li> <li>&quot;set_series(<i>name</i>, [ <i>item1</i>, <i>item2</i>, ... ]&quot; <p>Adds a method that will return the next item in a series on each call. This can help to test error handling, by forcing a failure on the first method call and then subsequent successes. Note that the series does not repeat; it will eventually run out.</p> </li> <li>&quot;set_bound(<i>name</i>, <i>reference</i>)&quot; <p>Adds a method bound to a variable. Pass in a reference to a variable in your test. When you change the variable, the return value of the new method will change as well. This is often handier than replacing mock methods.</p> </li> <li>&quot;set_isa( <i>name1</i>, <i>name2</i>, ... <i>namen</i> )&quot; <p>Adds an apparent parent to the module, so that calling &quot;isa()&quot; on the mock will return true appropriately. Sometimes you really need this.</p> </li> <li>&quot;remove(<i>name</i>)&quot; <p>Removes a named method.</p> </li>
</ul>
<p><i>Checking Your Mocks</i></p>
<ul> <li>&quot;can( $method_name )&quot; <p>Returns a subroutine reference if this particular mocked object can handle the named method, false otherwise.</p> </li> <li>&quot;isa( $class_name )&quot; <p>Returns true if the invocant object mocks a particular class. You must have used &quot;set_isa()&quot; first.</p> </li> <li>&quot;called(<i>name</i>)&quot; <p>Checks to see if something has called a named method on the object. This returns a boolean value. The current implementation does not scale especially well, so use this sparingly if you need to search through hundreds of calls.</p> </li> <li>&quot;clear()&quot; <p>Clears the internal record of all method calls on the object. It's handy to do this every now and then. Note that this does not affect the mocked methods, only all of the methods called on the object to this point.</p> <p>It's handy to &quot;clear()&quot; methods in between series of tests. That makes it much easier to call &quot;next_method()&quot; without having to skip over the calls from the last set of tests.</p> </li> <li>&quot;next_call([ <i>position</i> ])&quot; <p>Returns the name and argument list of the next mocked method called on an object, in list context. In scalar context, returns only the method name. There are two important things to know about this method. First, it starts at the beginning of the call list. If your code runs like this:</p>  <pre>    $mock-&gt;set_true( 'foo' );
    $mock-&gt;set_true( 'bar' );
    $mock-&gt;set_true( 'baz' );
    $mock-&gt;foo();
    $mock-&gt;bar( 3, 4 );
    $mock-&gt;foo( 1, 2 );
    </pre> <p>Then you might see output of:</p>  <pre>    my ($name, $args) = $mock-&gt;next_call();
    print &quot;$name (@$args)&quot;;
    # prints 'foo'
    $name = $mock-&gt;next_call();
    print $name;
    # prints 'bar'
    ($name, $args) = $mock-&gt;next_call();
    print &quot;$name (@$args)&quot;;
    # prints 'foo 1 2'
    </pre> <p>If you provide an optional number as the <i>position</i> argument, the method will skip that many calls, returning the data for the last one skipped.</p>  <pre>    $mock-&gt;foo();
    $mock-&gt;bar();
    $mock-&gt;baz();
    $name = $mock-&gt;next_call();
    print $name;
    # prints 'foo'
    $name = $mock-&gt;next_call( 2 );
    print $name
    # prints 'baz'
    </pre> <p>When it reaches the end of the list, it returns undef. This is probably the most convenient method in the whole module, but for the sake of completeness and backwards compatibility (it takes me a while to reach the truest state of laziness!), there are several other methods.</p> </li> <li>&quot;call_pos(<i>position</i>)&quot; <p>Returns the name of the method called on the object at a specified position. This is handy if you need to test a certain order of calls. For example:</p>  <pre>    Some::Function( $mock );
    is( $mock-&gt;call_pos(1),  'setup',
        'Function() should first call setup()' );
    is( $mock-&gt;call_pos(-1), 'end',
        '... and last call end()' );
    </pre> <p>Positions can be positive or negative. Please note that the first position is, in fact, 1. (This may change in the future. I like it, but am willing to reconsider.)</p> </li> <li>&quot;call_args(<i>position</i>)&quot; <p>Returns a list of the arguments provided to the method called at the appropriate position. Following the test above, one might say:</p>  <pre>    is( ($mock-&gt;call_args(1))[0], $mock,
        '... passing the object to setup()' );
    is( scalar $mock-&gt;call_args(-1), 0,
        '... and no args to end()' );
    </pre> </li> <li>&quot;call_args_pos(<i>call position</i>, <i>argument position</i>)&quot; <p>Returns the argument at the specified position for the method call at the specified position. One might rewrite the first test of the last example as:</p>  <pre>    is( $mock-&gt;call_args_pos(1, 1), $mock,
        '... passing the object to setup()');
    </pre> </li> <li>&quot;call_args_string(<i>position</i>, [ <i>separator</i> ])&quot; <p>Returns a stringified version of the arguments at the specified position. If no separator is given, they will not be separated. This can be used as:</p>  <pre>    is( $mock-&gt;call_args_string(1), &quot;$mock initialize&quot;,
        '... passing object, initialize as arguments' );
    </pre> </li> <li>&quot;called_ok(<i>method name</i>, [ <i>test name</i> ])&quot; <p>Tests to see whether a method of the specified name has been called on the object. This and the following methods use Test::Builder, so they integrate nicely with a test suite built around Test::Simple, Test::More, or anything else compatible:</p>  <pre>    $mock-&gt;foo();
    $mock-&gt;called_ok( 'foo' );
    </pre> <p>A generic default test name is provided.</p> </li> <li>&quot;called_pos_ok(<i>position</i>, <i>method name</i>, [ <i>test name</i> ])&quot; <p>Tests to see whether the named method was called at the specified position. A default test name is provided.</p> </li> <li>&quot;called_args_pos_is(<i>method position</i>, <i>argument position</i>, <i>expected</i>, [ <i>test name</i> ])&quot; <p>Tests to see whether the argument at the appropriate position of the method in the specified position equals a specified value. A default, rather non-descript test name is provided.</p> </li> <li>&quot;called_args_string_is(<i>method position</i>, <i>separator</i>, <i>expected</i>, [ <i>test name</i> ])&quot; <p>Joins together all of the arguments to a method at the appropriate position and matches against a specified string. A generically bland test name is provided by default. You can probably do much better.</p> </li> <li>&quot;check_class_loaded( $class_name )&quot; <p>Attempts to determine whether you have a class of the given name loaded and compiled. Returns true or false.</p> </li>
</ul>
<p><i>Logging</i></p>
<p>Test::MockObject logs all mocked methods by default. Sometimes you don't want to do this. To prevent logging all calls to a given method, prepend the name of the method with &quot;-&quot; when mocking it.</p>
<p>That is:</p>

<pre>    $mock-&gt;set_true( '-foo', 'bar' );
</pre>
<p>will set mock both &quot;foo()&quot; and &quot;bar()&quot;, causing both to return true. However, the object will log only calls to &quot;bar()&quot;, not &quot;foo()&quot;. To log &quot;foo()&quot; again, merely mock it again without the leading &quot;-&quot;:</p>

<pre>    $mock-&gt;set_true( 'foo' );
</pre>
<p>$mock will log all subsequent calls to &quot;foo()&quot; again.</p>
<p><i>Subclassing</i></p>
<p>There are two methods provided for subclassing:</p>
<ul> <li>&quot;dispatch_mocked_method( $method_name, @_ )&quot; <p>This method determines how to call a method (named as $method_name) not available in this class. It also controls logging. You may or may not find it useful, but I certainly take advantage of it for Test::MockObject::Extends.</p> </li> <li>&quot;log_call( $method_name, @_ )&quot; <p>This method tracks the call of the named method and its arguments.</p> </li>
</ul> <h2>TODO</h2>
<ul> <li>Add a factory method to avoid namespace collisions (soon)</li> <li>Add more useful methods (catch &quot;import()&quot;?)</li>
</ul> <h2>AUTHOR</h2>
<p>chromatic, &lt;chromatic at wgz dot org&gt;</p>
<p>Thanks go to Curtis 'Ovid' Poe, as well as ONSITE! Technology, Inc., for finding several bugs and providing several constructive suggestions.</p>
<p>Jay Bonci also found a false positive in &quot;called_ok()&quot;. Thanks!</p>
<p>Chris Winters was the first to report I'd accidentally scheduled 0.12 for deletion without uploading a newer version. He also gave useful feedback on Test::MockObject::Extends.</p>
<p>Stevan Little provided the impetus and code for &quot;set_isa()&quot;.</p>
<p>Nicholas Clark found a documentation error.</p>
<p>Mutant suggested a potential problem with <b>fake_module()</b>.</p> <h2>SEE ALSO</h2>
<p>perl, Test::Tutorial, Test::More, http://www.perl.com/pub/a/2001/12/04/testing.html, and http://www.perl.com/pub/a/2002/07/10/tmo.html.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 - 2016 by chromatic &lt;chromatic at wgz dot org&gt;.</p>
<p>This program is free software; you can use, modify, and redistribute it under the same terms as Perl 5.24 itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
