---
title: "Test::Base(3)"
name: "test-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-base/"
description: "Test::Base – A Data Driven Testing Framework"
---

<p>Test::Base – A Data Driven Testing Framework</p> <h2>SYNOPSIS</h2>
<p>A new test module:</p><pre><code>    # lib/MyProject/Test.pm
    package MyProject::Test;
    use Test::Base -Base;
    use MyProject;
    package MyProject::Test::Filter;
    use Test::Base::Filter -base;
    sub my_filter {
        return MyProject-&gt;do_something(shift);
    }</code></pre><p>A sample test:</p><pre><code>    # t/sample.t
    use MyProject::Test;
    plan tests =&gt; 1 * blocks;
    run_is input =&gt; 'expected';
    sub local_filter {
        s/my/your/;
    }
    __END__
    === Test one (the name of the test)
    --- input my_filter local_filter
    my
    input
    lines
    --- expected
    expected
    output
    === Test two
    This is an optional description
    of this particular test.
    --- input my_filter
    other
    input
    lines
    --- expected
    other expected
    output</code></pre><h2>DESCRIPTION</h2>
<p>Testing is usually the ugly part of Perl module authoring. Perl gives you a standard way to run tests with Test::Harness, and basic testing primitives with Test::More. After that you are pretty much on your own to develop a testing framework and philosophy. Test::More encourages you to make your own framework by subclassing Test::Builder, but that is not trivial.</p>
<p>Test::Base gives you a way to write your own test framework base class that <i>is</i> trivial. In fact it is as simple as two lines:</p>

<pre>    package MyTestFramework;
    use Test::Base -Base;
</pre>
<p>A module called &quot;MyTestFramework.pm&quot; containing those two lines, will give all the power of Test::More and all the power of Test::Base to every test file that uses it. As you build up the capabilities of &quot;MyTestFramework&quot;, your tests will have all of that power as well.</p>
<p>&quot;MyTestFramework&quot; becomes a place for you to put all of your reusable testing bits. As you write tests, you will see patterns and duplication, and you can &quot;upstream&quot; them into &quot;MyTestFramework&quot;. Of course, you don't have to subclass Test::Base at all. You can use it directly in many applications, including everywhere you would use Test::More.</p>
<p>Test::Base concentrates on offering reusable data driven patterns, so that you can write tests with a minimum of code. At the heart of all testing you have inputs, processes and expected outputs. Test::Base provides some clean ways for you to express your input and expected output data, so you can spend your</p>

<pre>      time focusing on that rather than your code scaffolding.
</pre> <h2>EXPORTED FUNCTIONS</h2>
<p>Test::Base extends Test::More and exports all of its functions. So you can basically write your tests the same as Test::More. Test::Base also exports many functions of its own:</p>
<dl> 
<dt>&quot;is(actual, expected, [test-name])&quot;</dt> 
<dd>This is the equivalent of Test::More's &quot;is&quot; function with one interesting twist. If your actual and expected results differ and the output is multi- line, this function will show you a unified diff format of output. Consider the benefit when looking for the one character that is different in hundreds of lines of output! <p>Diff output requires the optional &quot;Text::Diff&quot; CPAN module. If you don't have this module, the is() function will simply give you normal Test::More output. To disable diffing altogether, set the &quot;TEST_SHOW_NO_DIFFS&quot; environment variable (or $ENV{TEST_SHOW_NO_DIFFS}) to a true value. You can also call the &quot;no_diff&quot; function as a shortcut.</p> </dd> 
<dt>blocks( [data-section-name] )</dt> 
<dd>The most important function is &quot;blocks&quot;. In list context it returns a list of &quot;Test::Base::Block&quot; objects that are generated from the test specification in the &quot;DATA&quot; section of your test file. In scalar context it returns the number of objects. This is useful to calculate your Test::More plan. <p>Each Test::Base::Block object has methods that correspond to the names of that object's data sections. There is also a &quot;name&quot; and a &quot;description&quot; method for accessing those parts of the block if they were specified.</p> <p>The &quot;blocks&quot; function can take an optional single argument, that indicates to only return the blocks that contain a particular named data section. Otherwise &quot;blocks&quot; returns all blocks.</p>  <pre>    my @all_of_my_blocks = blocks;
    my @just_the_foo_blocks = blocks('foo');
    </pre> </dd> 
<dt>next_block()</dt> 
<dd>You can use the next_block function to iterate over all the blocks.  <pre>    while (my $block = next_block) {
        ...
    }
    </pre> <p>It returns undef after all blocks have been iterated over. It can then be called again to reiterate.</p> </dd> 
<dt>first_block()</dt> 
<dd>Returns the first block or undef if there are none. It resets the iterator to the &quot;next_block&quot; function.</dd> 
<dt>run(&amp;subroutine)</dt> 
<dd>There are many ways to write your tests. You can reference each block individually or you can loop over all the blocks and perform a common operation. The &quot;run&quot; function does the looping for you, so all you need to do is pass it a code block to execute for each block. <p>The &quot;run&quot; function takes a subroutine as an argument, and calls the sub one time for each block in the specification. It passes the current block object to the subroutine.</p>  <pre>    run {
        my $block = shift;
        is(process($block-&gt;foo), $block-&gt;bar, $block-&gt;name);
    };
    </pre> </dd> 
<dt>&quot;run_is([data_name1, data_name2])&quot;</dt> 
<dd>Many times you simply want to see if two data sections are equivalent in every block, probably after having been run through one or more filters. With the &quot;run_is&quot; function, you can just pass the names of any two data sections that exist in every block, and it will loop over every block comparing the two sections.  <pre>    run_is 'foo', 'bar';
    </pre> <p>If no data sections are given &quot;run_is&quot; will try to detect them automatically.</p> <p>NOTE: Test::Base will silently ignore any blocks that don't contain <br/> both sections.</p> </dd> 
<dt>&quot;is_deep($data1, $data2, $test_name)&quot;</dt> 
<dd>Like Test::More's &quot;is_deeply&quot; but uses the more correct Test::Deep module.</dd> 
<dt>&quot;run_is_deeply([data_name1, data_name2])&quot;</dt> 
<dd>Like &quot;run_is_deeply&quot; but uses &quot;is_deep&quot; which uses the more correct Test::Deep.</dd> 
<dt>&quot;run_is_deeply([data_name1, data_name2])&quot;</dt> 
<dd>Like &quot;run_is&quot; but uses &quot;is_deeply&quot; for complex data structure comparison.</dd> 
<dt>&quot;run_is_deeply([data_name1, data_name2])&quot;</dt> 
<dd>Like &quot;run_is_deeply&quot; but uses &quot;is_deep&quot; which uses the more correct Test::Deep.</dd> 
<dt>&quot;run_like([data_name, regexp | data_name]);&quot;</dt> 
<dd>The &quot;run_like&quot; function is similar to &quot;run_is&quot; except the second argument is a regular expression. The regexp can either be a &quot;qr{}&quot; object or a data section that has been filtered into a regular expression.  <pre>    run_like 'foo', qr{&lt;html.*};
    run_like 'foo', 'match';
    </pre> </dd> 
<dt>&quot;run_unlike([data_name, regexp | data_name]);&quot;</dt> 
<dd>The &quot;run_unlike&quot; function is similar to &quot;run_like&quot;, except the opposite.  <pre>    run_unlike 'foo', qr{&lt;html.*};
    run_unlike 'foo', 'no_match';
    </pre> </dd> 
<dt>&quot;run_compare(data_name1, data_name2)&quot;</dt> 
<dd>The &quot;run_compare&quot; function is like the &quot;run_is&quot;, &quot;run_is_deeply&quot; and the &quot;run_like&quot; functions all rolled into one. It loops over each relevant block and determines what type of comparison to do. <p>NOTE: If you do not specify either a plan, or run any tests, the <br/> &quot;run_compare&quot; function will automatically be run.</p> </dd> 
<dt>&quot;delimiters($block_delimiter, $data_delimiter)&quot;</dt> 
<dd>Override the default delimiters of &quot;===&quot; and &quot;---&quot;.</dd> 
<dt>spec_file($file_name)</dt> 
<dd>By default, Test::Base reads its input from the DATA section. This function tells it to get the spec from a file instead.</dd> 
<dt>spec_string($test_data)</dt> 
<dd>By default, Test::Base reads its input from the DATA section. This function tells it to get the spec from a string that has been prepared somehow.</dd> 
<dt>&quot;filters( @filters_list or $filters_hashref )&quot;</dt> 
<dd>Specify a list of additional filters to be applied to all blocks. See &quot;FILTERS&quot; below. <p>You can also specify a hash ref that maps data section names to an array ref of filters for that data type.</p>  <pre>    filters {
        xxx =&gt; [qw(chomp lines)],
        yyy =&gt; ['yaml'],
        zzz =&gt; 'eval',
    };
    </pre> <p>If a filters list has only one element, the array ref is optional.</p> </dd> 
<dt>&quot;filters_delay( [1 | 0] );&quot;</dt> 
<dd>By default Test::Base::Block objects are have all their filters run ahead of time. There are testing situations in which it is advantageous to delay the filtering. Calling this function with no arguments or a true value, causes the filtering to be delayed.  <pre>    use Test::Base;
    filters_delay;
    plan tests =&gt; 1 * blocks;
    for my $block (blocks) {
        ...
        $block-&gt;run_filters;
        ok($block-&gt;is_filtered);
        ...
    }
    </pre> <p>In the code above, the filters are called manually, using the &quot;run_filters&quot; method of Test::Base::Block. In functions like &quot;run_is&quot;, where the tests are run automatically, filtering is delayed until right before the test.</p> </dd> 
<dt>filter_arguments()</dt> 
<dd>Return the arguments after the equals sign on a filter.  <pre>    sub my_filter {
        my $args = filter_arguments;
        # is($args, 'whazzup');
        ...
    }
    __DATA__
    === A test
    --- data my_filter=whazzup
    </pre> </dd> 
<dt>tie_output()</dt> 
<dd>You can capture STDOUT and STDERR for operations with this function:  <pre>    my $out = '';
    tie_output(*STDOUT, $out);
    print &quot;Hey!\n&quot;;
    print &quot;Che!\n&quot;;
    untie *STDOUT;
    is($out, &quot;Hey!\nChe!\n&quot;);
    </pre> </dd> 
<dt>no_diff()</dt> 
<dd>Turn off diff support for <b>is()</b> in a test file.</dd> 
<dt>default_object()</dt> 
<dd>Returns the default Test::Base object. This is useful if you feel the need to do an OO operation in otherwise functional test code. See OO below.</dd> 
<dt>&quot;WWW() XXX() YYY() ZZZ()&quot;</dt> 
<dd>These debugging functions are exported from the Spiffy.pm module. See Spiffy for more info.</dd> 
<dt>&quot;croak() carp() cluck() confess()&quot;</dt> 
<dd>You can use the functions from the Carp module without needing to import them. Test::Base does it for you by default.</dd>
</dl> <h2>TEST SPECIFICATION</h2>
<p>Test::Base allows you to specify your test data in an external file, the DATA section of your program or from a scalar variable containing all the text input.</p>
<p>A <i>test specification</i> is a series of text lines. Each test (or block) is separated by a line containing the block delimiter and an optional test &quot;name&quot;. Each block is further subdivided into named sections with a line containing the data delimiter and the data section name. A &quot;description&quot; of the test can go on lines after the block delimiter but before the first data section.</p>
<p>Here is the basic layout of a specification:</p>

<pre>    === &lt;block name 1&gt;
    &lt;optional block description lines&gt;
    --- &lt;data section name 1&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
    --- &lt;data section name 2&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
    --- &lt;data section name n&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
    === &lt;block name 2&gt;
    &lt;optional block description lines&gt;
    --- &lt;data section name 1&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
    --- &lt;data section name 2&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
    --- &lt;data section name n&gt; &lt;filter-1&gt; &lt;filter-2&gt; &lt;filter-n&gt;
    &lt;test data lines&gt;
</pre>
<p>Here is a code example:</p>

<pre>    use Test::Base;
    delimiters qw(### :::);
    # test code here
    __END__
    ### Test One
    We want to see if foo and bar
    are really the same...
    ::: foo
    a foo line
    another foo line
    ::: bar
    a bar line
    another bar line
    ### Test Two
    ::: foo
    some foo line
    some other foo line
    ::: bar
    some bar line
    some other bar line
    ::: baz
    some baz line
    some other baz line
</pre>
<p>This example specifies two blocks. They both have foo and bar data sections. The second block has a baz component. The block delimiter is &quot;###&quot; and the data delimiter is &quot;:::&quot;.</p>
<p>The default block delimiter is &quot;===&quot; and the default data delimiter is &quot;--- &quot;.</p>
<p>There are some special data section names used for control purposes:</p>

<pre>    --- SKIP
    --- ONLY
    --- LAST
</pre>
<p>A block with a SKIP section causes that test to be ignored. This is useful to disable a test temporarily.</p>
<p>A block with an ONLY section causes only that block to be used. This is useful when you are concentrating on getting a single test to pass. If there is more than one block with ONLY, the first one will be chosen.</p>
<p>Because ONLY is very useful for debugging and sometimes you forgot to remove the ONLY flag before committing to the VCS or uploading to CPAN, Test::Base by default gives you a diag message saying <i>I found ONLY ... maybe you're</i> <i>debugging?</i>. If you don't like it, use &quot;no_diag_on_only&quot;.</p>
<p>A block with a LAST section makes that block the last one in the specification. All following blocks will be ignored.</p> <h2>FILTERS</h2>
<p>The real power in writing tests with Test::Base comes from its filtering capabilities. Test::Base comes with an ever growing set of useful generic filters than you can sequence and apply to various test blocks. That means you can specify the block serialization in the most readable format you can find, and let the filters translate it into what you really need for a test. It is easy to write your own filters as well.</p>
<p>Test::Base allows you to specify a list of filters to each data section of each block. The default filters are &quot;norm&quot; and &quot;trim&quot;. These filters will be applied (in order) to the data after it has been parsed from the specification and before it is set into its Test::Base::Block object.</p>
<p>You can add to the default filter list with the &quot;filters&quot; function. You can specify additional filters to a specific block by listing them after the section name on a data section delimiter line.</p>
<p>Example:</p>

<pre>    use Test::Base;
    filters qw(foo bar);
    filters { perl =&gt; 'strict' };
    sub upper { uc(shift) }
    __END__
    === Test one
    --- foo trim chomp upper
    ...
    --- bar -norm
    ...
    --- perl eval dumper
    my @foo = map {
        - $_;
    } 1..10;
    \ @foo;
</pre>
<p>Putting a &quot;-&quot; before a filter on a delimiter line, disables that filter.</p> <h3>Scalar vs List</h3>
<p>Each filter can take either a scalar or a list as input, and will return either a scalar or a list. Since filters are chained together, it is important to learn which filters expect which kind of input and return which kind of output.</p>
<p>For example, consider the following filter list:</p>

<pre>    norm trim lines chomp array dumper eval
</pre>
<p>The data always starts out as a single scalar string. &quot;norm&quot; takes a scalar and returns a scalar. &quot;trim&quot; takes a list and returns a list, but a scalar is a valid list. &quot;lines&quot; takes a scalar and returns a list. &quot;chomp&quot; takes a list and returns a list. &quot;array&quot; takes a list and returns a scalar (an anonymous array reference containing the list elements). &quot;dumper&quot; takes a list and returns a scalar. &quot;eval&quot; takes a scalar and creates a list.</p>
<p>A list of exactly one element works fine as input to a filter requiring a scalar, but any other list will cause an exception. A scalar in list context is considered a list of one element.</p>
<p>Data accessor methods for blocks will return a list of values when used in list context, and the first element of the list in scalar context. This is usually &quot;the right thing&quot;, but be aware.</p> <h3>The Stock Filters</h3>
<p>Test::Base comes with large set of stock filters. They are in the &quot;Test::Base::Filter&quot; module. See Test::Base::Filter for a listing and description of these filters.</p> <h3>Rolling Your Own Filters</h3>
<p>Creating filter extensions is very simple. You can either write a <i>function</i> in the &quot;main&quot; namespace, or a <i>method</i> in the &quot;Test::Base::Filter&quot; namespace or a subclass of it. In either case the text and any extra arguments are passed in and you return whatever you want the new value to be.</p>
<p>Here is a self explanatory example:</p>

<pre>    use Test::Base;
    filters 'foo', 'bar=xyz';
    sub foo {
        transform(shift);
    }
    sub Test::Base::Filter::bar {
        my $self = shift;       # The Test::Base::Filter object
        my $data = shift;
        my $args = $self-&gt;current_arguments;
        my $current_block_object = $self-&gt;block;
        # transform $data in a barish manner
        return $data;
    }
</pre>
<p>If you use the method interface for a filter, you can access the block internals by calling the &quot;block&quot; method on the filter object.</p>
<p>Normally you'll probably just use the functional interface, although all the builtin filters are methods.</p>
<p>Note that filters defined in the &quot;main&quot; namespace can look like:</p>

<pre>    sub filter9 {
        s/foo/bar/;
    }
</pre>
<p>since Test::Base automatically munges the input string into $_ variable and checks the return value of the function to see if it looks like a number. If you must define a filter that returns just a single number, do it in a different namespace as a method. These filters don't allow the simplistic $_ munging.</p> <h2>OO</h2>
<p>Test::Base has a nice functional interface for simple usage. Under the hood everything is object oriented. A default Test::Base object is created and all the functions are really just method calls on it.</p>
<p>This means if you need to get fancy, you can use all the object oriented stuff too. Just create new Test::Base objects and use the functions as methods.</p>

<pre>    use Test::Base;
    my $blocks1 = Test::Base-&gt;new;
    my $blocks2 = Test::Base-&gt;new;
    $blocks1-&gt;delimiters(qw(!!! @@@))-&gt;spec_file('test1.txt');
    $blocks2-&gt;delimiters(qw(### $$$))-&gt;spec_string($test_data);
    plan tests =&gt; $blocks1-&gt;blocks + $blocks2-&gt;blocks;
    # ... etc
</pre> <h2>THE &quot;TEST::BASE::BLOCK&quot; CLASS</h2>
<p>In Test::Base, blocks are exposed as Test::Base::Block objects. This section lists the methods that can be called on a Test::Base::Block object. Of course, each data section name is also available as a method.</p>
<dl> 
<dt>name()</dt> 
<dd>This is the optional short description of a block, that is specified on the block separator line.</dd> 
<dt>description()</dt> 
<dd>This is an optional long description of the block. It is the text taken from between the block separator and the first data section.</dd> 
<dt>seq_num()</dt> 
<dd>Returns a sequence number for this block. Sequence numbers begin with 1.</dd> 
<dt>blocks_object()</dt> 
<dd>Returns the Test::Base object that owns this block.</dd> 
<dt>run_filters()</dt> 
<dd>Run the filters on the data sections of the blocks. You don't need to use this method unless you also used the &quot;filters_delay&quot; function.</dd> 
<dt>is_filtered()</dt> 
<dd>Returns true if filters have already been run for this block.</dd> 
<dt>original_values()</dt> 
<dd>Returns a hash of the original, unfiltered values of each data section.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>One of the nicest things about Test::Base is that it is easy to subclass. This is very important, because in your personal project, you will likely want to extend Test::Base with your own filters and other reusable pieces of your test framework.</p>
<p>Here is an example of a subclass:</p>

<pre>    package MyTestStuff;
    use Test::Base -Base;
    our @EXPORT = qw(some_func);
    sub some_func {
        (my ($self), @_) = find_my_self(@_);
        ...
    }
    package MyTestStuff::Block;
    use base 'Test::Base::Block';
    sub desc {
        $self-&gt;description(@_);
    }
    package MyTestStuff::Filter;
    use base 'Test::Base::Filter';
    sub upper {
        $self-&gt;assert_scalar(@_);
        uc(shift);
    }
</pre>
<p>Note that you don't have to re-Export all the functions from Test::Base. That happens automatically, due to the powers of Spiffy.</p>
<p>The first line in &quot;some_func&quot; allows it to be called as either a function or a method in the test code.</p> <h2>DISTRIBUTION SUPPORT</h2>
<p>You might be thinking that you do not want to use Test::Base in you modules, because it adds an installation dependency. Fear not. Module::Install::TestBase takes care of that.</p>
<p>Just write a Makefile.PL that looks something like this:</p>

<pre>    use inc::Module::Install;
    name            'Foo';
    all_from        'lib/Foo.pm';
    use_test_base;
    WriteAll;
</pre>
<p>The line with &quot;use_test_base&quot; will automatically bundle all the code the user needs to run Test::Base based tests.</p> <h2>OTHER COOL FEATURES</h2>
<p>Test::Base automatically adds:</p>

<pre>    use strict;
    use warnings;
</pre>
<p>to all of your test scripts and Test::Base subclasses. A Spiffy feature indeed.</p> <h2>HISTORY</h2>
<p>This module started its life with the horrible and ridicule inducing name &quot;Test::Chunks&quot;. It was renamed to &quot;Test::Base&quot; with the hope that it would be seen for the very useful module that it has become. If you are switching from &quot;Test::Chunks&quot; to &quot;Test::Base&quot;, simply substitute the concept and usage of &quot;chunks&quot; to &quot;blocks&quot;.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2018. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
