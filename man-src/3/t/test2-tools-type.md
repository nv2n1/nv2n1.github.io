---
title: "Test2::Tools::Type(3)"
name: "test2-tools-type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-type/"
description: "Test2::Tools::Type – Tools for checking data types"
---

<p>Test2::Tools::Type – Tools for checking data types</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test2::Tools::Type;
    is_integer(1, "is 1 integer?");         # pass, yes it is
    is_integer('1', "is '1' an integer?");  # fail, no it's a string
    SKIP: {
        skip "Your perl is too old" unless(bool_supported());
        is_bool(1 == 2, "is false a Boolean?");   # pass, yes it is
        is_bool(3.1415, "is pi a Boolean?");      # fail, no it isn't
    }
    like
        { should_be_int =&gt; 1, other_stuff =&gt; "we don't care about this" },
        hash {
            field should_be_int =&gt; type('integer');
        },
        "is the should_be_int field an integer?";</code></pre><p>or if you want even more check functions:</p><pre><code>    use Test2::V0;
    use Test2::Tools::Type qw(:extras);
    is_hashref($foo);</code></pre><h2>OVERVIEW</h2>
<p>Sometimes you don't want to be too precise in your tests, you just want to check that your code returns the right type of result but you don't care whether it's returning 192 or 193 - just checking that it returns an integer is good enough.</p> <h2>FUNCTIONS</h2>
<p>All these are exported by default.</p> <h3>bool_supported</h3>
<p>Returns true if your perl is recent enough to have the Boolean type, false otherwise. It will be true if your perl is version 5.35.7 or higher.</p> <h3>is_bool</h3>
<p>Emits a test pass if its argument is a Boolean - ie is the result of a comparison - and a fail otherwise.</p>
<p>It is a fatal error to call this on a perl that is too old. If your tests need to run on perl 5.35.6 or earlier then you will need to check &quot;bool_supported&quot; before using it. See the &quot;SYNOPSIS&quot; above.</p> <h3>is_integer</h3>
<p>Emits a test pass if its argument is an integer and a fail otherwise. Note that it can tell the difference between 1 (an integer) and '1' (a string).</p> <h3>is_number</h3>
<p>Emits a test pass if its argument is a number and a fail otherwise. Note that it can tell the difference between 1 (a number), 1.2 (also a number) and '1' (a string).</p> <h3>type</h3>
<p>Returns a check that you can use in a test such as:</p>

<pre>    like
        { int =&gt; 1 },
        hash { field int =&gt; type('integer'); },
        &quot;the 'int' field is an integer&quot;;
</pre>
<p>You can negate the test with a &quot;!&quot; thus. This test will fail:</p>

<pre>    like
        { int =&gt; 1 },
        hash { field int =&gt; !type('integer'); },
        &quot;the 'int' field is an integer&quot;;
</pre>
<p>You can supply more than one argument, so if you want to check that something is a <i>positive</i> integer, for example, you can do:</p>

<pre>    is(94, type(qw(positive integer)));
</pre>
<p>You can check something's type and value:</p>

<pre>    # this uses 'number' from Test2::Tools::Compare
    is($foo, type('integer', number(94)));
</pre>
<p>And indeed you can use any other Test2 checker:</p>

<pre>    # 'in_set' also comes from Test2::Tools::Compare
    is($foo, type('integer', in_set(1, 5, 8)));
</pre>
<p>Valid arguments are any other Test2 checker (specifically, anything that inherits from Test2::Compare::Base), and any of the &quot;is_*&quot; methods' names, with the leading &quot;is_&quot; removed. You can see a list of supported types thus:</p>

<pre>    $ perl -MTest2::Tools::Type=show_types
</pre>
<p>or to include the extra functions:</p>

<pre>    $ perl -MTest2::Tools::Type=show_types,:extras
</pre> <h2>EXTRA FUNCTIONS</h2>
<p>By default the only check functions you get are those that are thin wrappers around Scalar::Type. If you pass the &quot;:extras&quot; argument at &quot;use&quot;-time then all the following are available as well:</p> <h3>regex_supported</h3>
<p>Returns true if your perl can reliably report the difference between a regex and a reference to a scalar, or false otherwise. It will be true if your perl is version 5.12 or higher.</p> <h3>is_positive, is_negative</h3>
<p>Emit a test pass/fail depending on the argument's sign. Note that 0 is considered neither positive nor negative.</p> <h3>is_zero</h3>
<p>Emit a pass/fail depending on whether the argument is zero.</p> <h3>is_ref</h3>
<p>Emit a pass/fail depending on whether the argument is a reference. This includes blessed objects.</p> <h3>is_object</h3>
<p>Emit a pass/fail depending on whether the argument is a blessed object.</p> <h3>is_regex</h3>
<p>Emit a test pass if its argument is a regex, and a fail otherwise.</p>
<p>It is a fatal error to call this on a perl that is too old. If your tests need to run on perl 5.10.1 or earlier then you will need to check &quot;regex_supported&quot; before using it.</p> <h3>is_hashref, is_arrayref, is_scalarref, is_coderef, is_globref, is_regex, is_refref</h3>
<p>Emit a pass/fail if the argumet is a reference to something of the appropriate type.</p> <h2>CAVEATS</h2>
<p>The definitions of Boolean, integer and number are exactly the same as those in Scalar::Type, which this is a thin wrapper around.</p>
<p>Blessed objects will match both &quot;is_object&quot; and the appropriate &quot;is_*ref&quot;. If you need to check that something is a ref, but is <i>not</i> blessed, do something like:</p>

<pre>    is($foo, type(hashref =&gt; !type('object')));
</pre> <h2>SEE ALSO</h2>
<p>Scalar::Type</p>
<p>Test2</p> <h2>BUGS</h2>
<p>If you find any bugs please report them on Github, preferably with a test case.</p> <h2>FEEDBACK</h2>
<p>I welcome feedback about my code, especially constructive criticism.</p> <h2>AUTHOR, COPYRIGHT and LICENCE</h2>
<p>Copyright 2024 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>CONSPIRACY</h2>
<p>This module is also free-as-in-mason software.</p>
