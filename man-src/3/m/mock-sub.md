---
title: "Mock::Sub(3)"
name: "mock-sub"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-sub/"
description: "Mock::Sub – Mock package, object and standard subroutines, with unit testing in mind."
---

<p>Mock::Sub – Mock package, object and standard subroutines, with unit testing in mind.</p> <h2>SYNOPSIS</h2>
<pre><code>    # see EXAMPLES for a full use case and caveats
    use Mock::Sub;
    # disable warnings about mocking non-existent subs
    use Mock::Sub no_warnings =&gt; 1
    # create the parent mock object
    my $mock = Mock::Sub-&gt;new;
    # mock some subs...
    my $foo = $mock-&gt;mock('Package::foo');
    my $bar = $mock-&gt;mock('Package::bar');
    # wait until a mocked sub is called
    Package::foo();
    # then...
    $foo-&gt;name;         # name of sub that's mocked
    $foo-&gt;called;       # was the sub called?
    $foo-&gt;called_count; # how many times was it called?
    $foo-&gt;called_with;  # array of params sent to sub
    # have the mocked sub return something when it's called (list or scalar).
    $foo-&gt;return_value(1, 2, {a =&gt; 1});
    my @return = Package::foo;
    # have the mocked sub perform an action
    $foo-&gt;side_effect( sub { die "eval catch" if @_; } );
    eval { Package::foo(1); };
    like ($@, qr/eval catch/, "side_effect worked with params");
    # extract the parameters the sub was called with (if return_value or
    # side_effect is not used, we will return the parameters that were sent into
    # the mocked sub (list or scalar context)
    my @args = $foo-&gt;called_with;
    # reset the mock object for re-use within the same scope
    $foo-&gt;reset;
    # restore original functionality to the sub
    $foo-&gt;unmock;
    # re-mock a previously unmock()ed sub
    $foo-&gt;remock;
    # check if a sub is mocked
    my $state = $foo-&gt;mocked_state;
    # mock out a CORE:: function. Be warned that this *must* be done within
    # compile stage (BEGIN), and the function can NOT be unmocked prior
    # to the completion of program execution
    my ($mock, $caller);
    BEGIN {
        $mock = Mock::Sub-&gt;new;
        $caller = $mock-&gt;mock('caller');
    };
    $caller-&gt;return_value(55);
    caller(); # mocked caller() called</code></pre><h2>DESCRIPTION</h2>
<p>Easy to use and very lightweight module for mocking out sub calls. Very useful for testing areas of your own modules where getting coverage may be difficult due to nothing to test against, and/or to reduce test run time by eliminating the need to call subs that you really don't want or need to test.</p> <h2>EXAMPLE</h2>
<p>Here's a full example to get further coverage where it's difficult if not impossible to test certain areas of your code (eg: you have if/else statements, but they don't do anything but call other subs. You don't want to test the subs that are called, nor do you want to add statements to your code).</p>
<p>Note that if the end subroutine you're testing is NOT Object Oriented (and you're importing them into your module that you're testing), you have to mock them as part of your own namespace (ie. instead of Other::first, you'd mock MyModule::first).</p>

<pre>   # module you're testing:
    package MyPackage;
    
    use Other;
    use Exporter qw(import);
    @EXPORT_OK = qw(test);
   
    my $other = Other-&gt;new;
    sub test {
        my $arg = shift;
        
        if ($arg == 1){
            # how do you test this?... there's no return etc.
            $other-&gt;first();        
        }
        if ($arg == 2){
            $other-&gt;second();
        }
    }
    # your test file
    use MyPackage qw(test);
    use Mock::Sub;
    use Test::More tests =&gt; 2;
    my $mock = Mock::Sub-&gt;new;
    my $first = $mock-&gt;mock('Other::first');
    my $second = $mock-&gt;mock('Other::second');
    # coverage for first if() in MyPackage::test
    test(1);
    is ($first-&gt;called, 1, &quot;1st if() statement covered&quot;);
    # coverage for second if()
    test(2);
    is ($second-&gt;called, 1, &quot;2nd if() statement covered&quot;);
</pre> <h2>MOCK OBJECT METHODS</h2> <h3>&quot;new(%opts)&quot;</h3>
<p>Instantiates and returns a new &quot;Mock::Sub&quot; object, ready to be used to start creating mocked sub objects.</p>
<p>Optional options:</p>
<dl> 
<dt>&quot;return_value =&gt; $scalar&quot;</dt> 
<dd>Set this to have all mocked subs created with this mock object return anything you wish (accepts a single scalar only. See &quot;return_value()&quot; method to return a list and for further information). You can also set it in individual mocks only (see &quot;return_value()&quot; method).</dd> 
<dt>&quot;side_effect =&gt; $cref&quot;</dt> 
<dd>Set this in &quot;new()&quot; to have the side effect passed into all child mocks created with this object. See &quot;side_effect()&quot; method.</dd>
</dl> <h3>&quot;mock('sub', %opts)&quot;</h3>
<p>Instantiates and returns a new mock object on each call. 'sub' is the name of the subroutine to mock (requires full package name if the sub isn't in &quot;main::&quot;).</p>
<p>The mocked sub will return the parameters sent into the mocked sub if a return value isn't set, or a side effect doesn't return anything, if available. If in scalar context but a list was sent in, we'll return the first parameter in the list. In list context, we simply receive the parameters as they were sent in.</p>
<p>Optional parameters:</p>
<p>See &quot;new()&quot; for a description of the parameters. Both the &quot;return_value&quot; and &quot;side_effect&quot; parameters can be set in this method to individualize each mock object, and will override the global configuration if set in &quot;new()&quot;.</p>
<p>There's also &quot;return_value()&quot; and &quot;side_effect()&quot; methods if you want to set, change or remove these values after instantiation of a child sub object.</p> <h3>mocked_subs</h3>
<p>Returns a list of all the names of the subs that are currently mocked under the parent mock object.</p> <h3>mocked_objects</h3>
<p>Returns a list of all sub objects underneath the parent mock object, regardless if its sub is currently mocked or not.</p> <h3>mocked_state('Sub::Name')</h3>
<p>Returns 1 if the sub currently under the parent mock object is mocked or not, and 0 if not. Croaks if there hasn't been a child sub object created with this sub name.</p> <h2>SUB OBJECT METHODS</h2>
<p>These methods are for the children mocked sub objects returned from the parent mock object. See &quot;MOCK OBJECT METHODS&quot; for methods related to the parent mock object.</p> <h3>&quot;unmock&quot;</h3>
<p>Restores the original functionality back to the sub, and runs &quot;reset()&quot; on the object.</p> <h3>&quot;remock&quot;</h3>
<p>Re-mocks the sub within the object after calling &quot;unmock&quot; on it (accepts the side_effect and return_value parameters).</p> <h3>&quot;called&quot;</h3>
<p>Returns true (1) if the sub being mocked has been called, and false (0) if not.</p> <h3>&quot;called_count&quot;</h3>
<p>Returns the number of times the mocked sub has been called.</p> <h3>&quot;called_with&quot;</h3>
<p>Returns an array of the parameters sent to the subroutine. &quot;confess()s&quot; if we're called before the mocked sub has been called.</p> <h3>&quot;mocked_state&quot;</h3>
<p>Returns true (1) if the sub the object refers to is currently mocked, and false (0) if not.</p> <h3>&quot;name&quot;</h3>
<p>Returns the name of the sub being mocked.</p> <h3>&quot;side_effect($cref)&quot;</h3>
<p>Add (or change/delete) a side effect after instantiation.</p>
<p>Send in a code reference containing an action you'd like the mocked sub to perform.</p>
<p>The side effect function will receive all parameters sent into the mocked sub.</p>
<p>You can use both &quot;side_effect()&quot; and &quot;return_value()&quot; params at the same time. &quot;side_effect&quot; will be run first, and then &quot;return_value&quot;. Note that if &quot;side_effect&quot;'s last expression evaluates to any value whatsoever (even false), it will return that and &quot;return_value&quot; will be skipped.</p>
<p>To work around this and have the side_effect run but still get the return_value thereafter, write your cref to evaluate undef as the last thing it does: &quot;sub { ...; undef; }&quot;.</p> <h3>&quot;return_value&quot;</h3>
<p>Add (or change/delete) the mocked sub's return value after instantiation. Can be a scalar or list. Send in &quot;undef&quot; to remove previously set values.</p> <h3>&quot;reset&quot;</h3>
<p>Resets the functional parameters (&quot;return_value&quot;, &quot;side_effect&quot;), along with &quot;called()&quot; and &quot;called_count()&quot; back to undef/false. Does not restore the sub back to its original state.</p> <h2>NOTES</h2>
<p>This module has a backwards parent-child relationship. To use, you create a mock object using &quot;MOCK OBJECT METHODS&quot; &quot;new&quot; and &quot;mock&quot; methods, thereafter, you use the returned mocked sub object &quot;SUB OBJECT METHODS&quot; to perform the work.</p>
<p>The parent mock object retains certain information and statistics of the child mocked objects (and the subs themselves).</p>
<p>To mock CORE::GLOBAL functions, you *must* initiate within a &quot;BEGIN&quot; block (see &quot;SYNOPSIS&quot; for details). It is important that if you mock a CORE sub, it can't and won't be returned to its original state until after the entire program process tree exists. Period.</p>
<p>I didn't make this a &quot;Test::&quot; module (although it started that way) because I can see more uses than placing it into that category.</p> <h2>AUTHOR</h2>
<p>Steve Bertrand, &quot;&lt;steveb at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or requests at &lt;https://github.com/stevieb9/mock-sub/issues&gt;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/stevieb9/mock-sub&gt;</p> <h2>BUILD RESULTS</h2>
<p>CPAN Testers: &lt;http://matrix.cpantesters.org/?dist=Mock-Sub&gt;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Mock::Sub
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Python's MagicMock module.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Steve Bertrand.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
