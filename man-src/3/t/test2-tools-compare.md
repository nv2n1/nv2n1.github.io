---
title: "Test2::Tools::Compare(3)"
name: "test2-tools-compare"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-compare/"
description: "Test2::Tools::Compare – Tools for comparing deep data structures."
---

<p>Test2::Tools::Compare – Tools for comparing deep data structures.</p> <h2>DESCRIPTION</h2>
<p>Test::More had is_deeply(). This library is the Test2 version that can be used to compare data structures, but goes a step further in that it provides tools for building a data structure specification against which you can verify your data. There are both 'strict' and 'relaxed' versions of the tools.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Compare;
    # Hash for demonstration purposes
    my $some_hash = {a =&gt; 1, b =&gt; 2, c =&gt; 3};
    # Strict checking, everything must match
    is(
        $some_hash,
        {a =&gt; 1, b =&gt; 2, c =&gt; 3},
        "The hash we got matches our expectations"
    );
    # Relaxed Checking, only fields we care about are checked, and we can use a
    # regex to approximate a field.
    like(
        $some_hash,
        {a =&gt; 1, b =&gt; qr/\A[0-9]+\z/},
        "'a' is 1, 'b' is an integer, we don't care about 'c'."
    );</code></pre><h3>ADVANCED</h3><p>Declarative hash, array, and objects builders are available that allow you to generate specifications. These are more verbose than simply providing a hash, but have the advantage that every component you specify has a line number associated. This is helpful for debugging as the failure output will tell you not only which fields was incorrect, but also the line on which you declared the field.</p><pre><code>    use Test2::Tools::Compare qw{
        is like isnt unlike
        match mismatch validator
        hash array bag object meta number float rounded within string subset bool
        in_set not_in_set check_set
        item field call call_list call_hash prop check all_items all_keys all_vals all_values
        etc end filter_items
        T F D DF E DNE FDNE U L
        event fail_events
        exact_ref
    };
    is(
        $some_hash,
        hash {
            field a =&gt; 1;
            field b =&gt; 2;
            field c =&gt; 3;
        },
        "Hash matches spec"
    );</code></pre><h2>COMPARISON TOOLS</h2>
<dl> 
<dt>$bool = is($got, $expect)</dt> 
 
<dt>$bool = is($got, $expect, $name)</dt> 
 
<dt>$bool = is($got, $expect, $name, @diag)</dt> 
<dd>$got is the data structure you want to check. $expect is what you want $got to look like. $name is an optional name for the test. @diag is optional diagnostics messages that will be printed to STDERR in event of failure, they will not be displayed when the comparison is successful. The boolean true/false result of the comparison is returned. <p>This is the strict checker. The strict checker requires a perfect match between $got and $expect. All hash fields must be specified, all array items must be present, etc. All non-scalar/hash/array/regex references must be identical (same memory address). Scalar, hash and array references will be traversed and compared. Regex references will be compared to see if they have the same pattern.</p>  <pre>    is(
        $some_hash,
        {a =&gt; 1, b =&gt; 2, c =&gt; 3},
        &quot;The hash we got matches our expectations&quot;
    );
    </pre> <p>The only exception to strictness is when it is given an $expect object that was built from a specification, in which case the specification determines the strictness. Strictness only applies to literal values/references that are provided and converted to a specification for you.</p>  <pre>    is(
        $some_hash,
        hash {    # Note: the hash function is not exported by default
            field a =&gt; 1;
            field b =&gt; match(qr/\A[0-9]+\z/);    # Note: The match function is not exported by default
            # Don't care about other fields.
        },
        &quot;The hash comparison is not strict&quot;
    );
    </pre> <p>This works for both deep and shallow structures. For instance you can use this to compare two strings:</p>  <pre>    is('foo', 'foo', &quot;strings match&quot;);
    </pre> <p><b>Note</b>: This is not the tool to use if you want to check if two references are the same exact reference, use ref_is() from the Test2::Tools::Ref plugin instead. <i>Most</i> of the time this will work as well, however there are problems if your reference contains a cycle and refers back to itself at some point. If this happens, an exception will be thrown to break an otherwise infinite recursion.</p> <p><b>Note</b>: Non-reference values will be compared as strings using &quot;eq&quot;, so that means strings '2.0' and '2' will not match, but numeric 2.0 and 2 will, since they are both stringified to '2'.</p> </dd> 
<dt>$bool = isnt($got, $expect)</dt> 
 
<dt>$bool = isnt($got, $expect, $name)</dt> 
 
<dt>$bool = isnt($got, $expect, $name, @diag)</dt> 
<dd>Opposite of is(). Does all the same checks, but passes when there is a mismatch.</dd> 
<dt>$bool = like($got, $expect)</dt> 
 
<dt>$bool = like($got, $expect, $name)</dt> 
 
<dt>$bool = like($got, $expect, $name, @diag)</dt> 
<dd>$got is the data structure you want to check. $expect is what you want $got to look like. $name is an optional name for the test. @diag is optional diagnostics messages that will be printed to STDERR in event of failure, they will not be displayed when the comparison is successful. The boolean true/false result of the comparison is returned. <p>This is the relaxed checker. This will ignore hash keys or array indexes that you do not actually specify in your $expect structure. In addition regex and sub references will be used as validators. If you provide a regex using &quot;qr/.../&quot;, the regex itself will be used to validate the corresponding value in the $got structure. The same is true for coderefs, the value is passed in as the first argument (and in $_) and the sub should return a boolean value. In this tool regexes will stringify the thing they are checking.</p>  <pre>    like(
        $some_hash,
        {a =&gt; 1, b =&gt; qr/\A[0-9]+\z/},
        &quot;'a' is 1, 'b' is an integer, we don't care about other fields&quot;
    );
    </pre> <p>This works for both deep and shallow structures. For instance you can use this to compare two strings:</p>  <pre>    like('foo bar', qr/^foo/, &quot;string matches the pattern&quot;);
    </pre> </dd> 
<dt>$bool = unlike($got, $expect)</dt> 
 
<dt>$bool = unlike($got, $expect, $name)</dt> 
 
<dt>$bool = unlike($got, $expect, $name, @diag)</dt> 
<dd>Opposite of like(). Does all the same checks, but passes when there is a mismatch.</dd>
</dl>
<p>The is(), isnt(), like(), and unlike() functions can be made to dump $got using Data::Dumper when tests fail by setting the &quot;T2_AUTO_DUMP&quot; environment variable to &quot;1&quot;. (Alternatively, &quot;T2_AUTO_DUMP&quot; can be set to the name of a Perl module providing a compatible Dump() method.) The &quot;T2_AUTO_DEPARSE&quot; environment variable can be used to enable Data::Dumper's deparsing of coderefs.</p> <h3>QUICK CHECKS</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>
<p>Quick checks are a way to quickly generate a common value specification. These can be used in structures passed into &quot;is&quot; and &quot;like&quot; through the $expect argument.</p>
<p>Example:</p>

<pre>    is($foo, T(), '$foo has a true value');
</pre>
<dl> 
<dt>$check = T()</dt> 
<dd>This verifies that the value in the corresponding $got structure is true, any true value will do.  <pre>    is($foo, T(), '$foo has a true value');
    is(
        { a =&gt; 'xxx' },
        { a =&gt; T() },
        &quot;The 'a' key is true&quot;
    );
    </pre> </dd> 
<dt>$check = F()</dt> 
<dd>This verifies that the value in the corresponding $got structure is false, any false value will do, <b>but the value must exist</b>.  <pre>    is($foo, F(), '$foo has a false value');
    is(
        { a =&gt; 0 },
        { a =&gt; F() },
        &quot;The 'a' key is false&quot;
    );
    </pre> <p>It is important to note that a nonexistent value does not count as false. This check will generate a failing test result:</p>  <pre>    is(
        { a =&gt; 1 },
        { a =&gt; 1, b =&gt; F() },
        &quot;The 'b' key is false&quot;
    );
    </pre> <p>This will produce the following output:</p>  <pre>    not ok 1 - The b key is false
    # Failed test &quot;The 'b' key is false&quot;
    # at some_file.t line 10.
    # +------+------------------+-------+---------+
    # | PATH | GOT              | OP    | CHECK   |
    # +------+------------------+-------+---------+
    # | {b}  | &lt;DOES NOT EXIST&gt; | FALSE | FALSE() |
    # +------+------------------+-------+---------+
    </pre> <p>In Perl, you can have behavior that is different for a missing key vs. a false key, so it was decided not to count a completely absent value as false. See the DNE() shortcut below for checking that a field is missing.</p> <p>If you want to check for false and/or DNE use the FDNE() check.</p> </dd> 
<dt>$check = D()</dt> 
<dd>This is to verify that the value in the $got structure is defined. Any value other than &quot;undef&quot; will pass. <p>This will pass:</p>  <pre>    is('foo', D(), 'foo is defined');
    </pre> <p>This will fail:</p>  <pre>    is(undef, D(), 'foo is defined');
    </pre> </dd> 
<dt>$check = U()</dt> 
<dd>This is to verify that the value in the $got structure is undefined. <p>This will pass:</p>  <pre>    is(undef, U(), 'not defined');
    </pre> <p>This will fail:</p>  <pre>    is('foo', U(), 'not defined');
    </pre> </dd> 
<dt>$check = <b>DF()</b></dt> 
<dd>This is to verify that the value in the $got structure is defined but false. Any false value other than &quot;undef&quot; will pass. <p>This will pass:</p>  <pre>    is(0, DF(), 'foo is defined but false');
    </pre> <p>These will fail:</p>  <pre>    is(undef, DF(), 'foo is defined but false');
    is(1, DF(), 'foo is defined but false');
    </pre> </dd> 
<dt>$check = E()</dt> 
<dd>This can be used to check that a value exists. This is useful to check that an array has more values, or to check that a key exists in a hash, even if the value is undefined. <p>These pass:</p>  <pre>    is(['a', 'b', undef], ['a', 'b', E()], &quot;There is a third item in the array&quot;);
    is({a =&gt; 1, b =&gt; 2}, {a =&gt; 1, b =&gt; E()}, &quot;The 'b' key exists in the hash&quot;);
    </pre> <p>These will fail:</p>  <pre>    is(['a', 'b'], ['a', 'b', E()], &quot;Third item exists&quot;);
    is({a =&gt; 1}, {a =&gt; 1, b =&gt; E()}, &quot;'b' key exists&quot;);
    </pre> </dd> 
<dt>$check = <b>DNE()</b></dt> 
<dd>This can be used to check that no value exists. This is useful to check the end bound of an array, or to check that a key does not exist in a hash. <p>These pass:</p>  <pre>    is(['a', 'b'], ['a', 'b', DNE()], &quot;There is no third item in the array&quot;);
    is({a =&gt; 1}, {a =&gt; 1, b =&gt; DNE()}, &quot;The 'b' key does not exist in the hash&quot;);
    </pre> <p>These will fail:</p>  <pre>    is(['a', 'b', 'c'], ['a', 'b', DNE()], &quot;No third item&quot;);
    is({a =&gt; 1, b =&gt; 2}, {a =&gt; 1, b =&gt; DNE()}, &quot;No 'b' key&quot;);
    </pre> </dd> 
<dt>$check = <b>FDNE()</b></dt> 
<dd>This is a combination of F() and DNE(). This will pass for a false value, or a nonexistent value.</dd> 
<dt>$check = L()</dt> 
<dd>This is to verify that the value in the $got structure is defined and has length. Any value other than &quot;undef&quot; or the empty string will pass (including references). <p>These will pass:</p>  <pre>    is('foo', L(), 'value is defined and has length');
    is([],    L(), 'value is defined and has length');
    </pre> <p>These will fail:</p>  <pre>    is(undef, L(), 'value is defined and has length');
    is('',    L(), 'value is defined and has length');
    </pre> </dd>
</dl> <h3>VALUE SPECIFICATIONS</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>
<dl> 
<dt>$check = string &quot;...&quot;</dt> 
<dd>Verify that the value matches the given string using the &quot;eq&quot; operator.</dd> 
<dt>$check = !string &quot;...&quot;</dt> 
<dd>Verify that the value does not match the given string using the &quot;ne&quot; operator.</dd> 
<dt>$check = number ...;</dt> 
<dd>Verify that the value matches the given number using the &quot;==&quot; operator.</dd> 
<dt>$check = !number ...;</dt> 
<dd>Verify that the value does not match the given number using the &quot;!=&quot; operator.</dd> 
<dt>$check = number_lt ...;</dt> 
 
<dt>$check = number_le ...;</dt> 
 
<dt>$check = number_ge ...;</dt> 
 
<dt>$check = number_gt ...;</dt> 
<dd>Verify that the value is less than, less than or equal to, greater than or equal to, or greater than the given number.</dd> 
<dt>$check = float ...;</dt> 
<dd>Verify that the value is approximately equal to the given number. <p>If a 'precision' parameter is specified, both operands will be rounded to 'precision' number of fractional decimal digits and compared with &quot;eq&quot;.</p>  <pre>  is($near_val, float($val, precision =&gt; 4), &quot;Near 4 decimal digits&quot;);
    </pre> <p>Otherwise, the check will be made within a range of +/- 'tolerance', with a default 'tolerance' of 1e-08.</p>  <pre>  is( $near_val, float($val, tolerance =&gt; 0.01), &quot;Almost there...&quot;);
    </pre> <p>See also &quot;within&quot; and &quot;rounded&quot;.</p> </dd> 
<dt>$check = !float ...;</dt> 
<dd>Verify that the value is not approximately equal to the given number. <p>If a 'precision' parameter is specified, both operands will be rounded to 'precision' number of fractional decimal digits and compared with &quot;eq&quot;.</p> <p>Otherwise, the check will be made within a range of +/- 'tolerance', with a default 'tolerance' of 1e-08.</p> <p>See also &quot;!within&quot; and &quot;!rounded&quot;.</p> </dd> 
<dt>$check = within($num, $tolerance);</dt> 
<dd>Verify that the value approximately matches the given number, within a range of +/- $tolerance. Compared using the &quot;==&quot; operator. <p>$tolerance is optional and defaults to 1e-08.</p> </dd> 
<dt>$check = !within($num, $tolerance);</dt> 
<dd>Verify that the value does not approximately match the given number within a range of +/- $tolerance. Compared using the &quot;!=&quot; operator. <p>$tolerance is optional and defaults to 1e-08.</p> </dd> 
<dt>$check = rounded($num, $precision);</dt> 
<dd>Verify that the value approximately matches the given number, when both are rounded to $precision number of fractional digits. Compared using the &quot;eq&quot; operator.</dd> 
<dt>$check = !rounded($num, $precision);</dt> 
<dd>Verify that the value does not approximately match the given number, when both are rounded to $precision number of fractional digits. Compared using the &quot;ne&quot; operator.</dd> 
<dt>$check = bool ...;</dt> 
<dd>Verify the value has the same boolean value as the given argument (XNOR).</dd> 
<dt>$check = !bool ...;</dt> 
<dd>Verify the value has a different boolean value from the given argument (XOR).</dd> 
<dt>$check = check_isa ...;</dt> 
<dd>Verify the value is an instance of the given class name.</dd> 
<dt>$check = !check_isa ...;</dt> 
<dd>Verify the value is not an instance of the given class name.</dd> 
<dt>$check = match qr/.../</dt> 
 
<dt>$check = !mismatch qr/.../</dt> 
<dd>Verify that the value matches the regex pattern. This form of pattern check will <b>NOT</b> stringify references being checked. <p><b>Note:</b> &quot;!mismatch()&quot; is documented for completion, please do not use it.</p> </dd> 
<dt>$check = !match qr/.../</dt> 
 
<dt>$check = mismatch qr/.../</dt> 
<dd>Verify that the value does not match the regex pattern. This form of pattern check will <b>NOT</b> stringify references being checked. <p><b>Note:</b> mismatch() was created before overloading of &quot;!&quot; for match() was a thing.</p> </dd> 
<dt>$check = validator(sub{ ... })</dt> 
 
<dt>$check = validator($NAME =&gt; sub{ ... })</dt> 
 
<dt>$check = validator($OP, $NAME, sub{ ... })</dt> 
<dd>The coderef is the only required argument. The coderef should check that the value is what you expect and return a boolean true or false. Optionally, you can specify a name and operator that are used in diagnostics. They are also provided to the sub itself as named parameters. <p>Check the value using this sub. The sub gets the value in $_, and it receives the value and several other items as named parameters.</p>  <pre>    my $check = validator(sub {
        my %params = @_;
        # These both work:
        my $got = $_;
        my $got = $params{got};
        # Check if a value exists at all
        my $exists = $params{exists}
        # What $OP (if any) did we specify when creating the validator
        my $operator = $params{operator};
        # What name (if any) did we specify when creating the validator
        my $name = $params{name};
        ...
        return $bool;
    }
    </pre> </dd> 
<dt>$check = exact_ref($ref)</dt> 
<dd>Check that the value is exactly the same reference as the one provided.</dd>
</dl> <h3>SET BUILDERS</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>
<dl> 
<dt>my $check = check_set($check1, $check2, ...)</dt> 
<dd>Check that the value matches ALL of the specified checks.</dd> 
<dt>my $check = in_set($check1, $check2, ...)</dt> 
<dd>Check that the value matches ONE OR MORE of the specified checks.</dd> 
<dt>not_in_set($check1, $check2, ...)</dt> 
<dd>Check that the value DOES NOT match ANY of the specified checks.</dd> 
<dt>check $thing</dt> 
<dd>Check that the value matches the specified thing.</dd>
</dl> <h3>HASH BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    $check = hash {
        field foo =&gt; 1;
        field bar =&gt; 2;
        # Ensure the 'baz' keys does not even exist in the hash.
        field baz =&gt; DNE();
        # Ensure the key exists, but is set to undef
        field bat =&gt; undef;
        # Any check can be used
        field boo =&gt; $check;
        # Set checks that apply to all keys or values. Can be done multiple
        # times, and each call can define multiple checks, all will be run.
        all_vals match qr/a/, match qr/b/;    # All values must have an 'a' and a 'b'
        all_keys match qr/x/;                 # All keys must have an 'x'
        ...
        end(); # optional, enforces that no other keys are present.
    };
</pre>
<dl> 
<dt>$check = hash { ... }</dt> 
<dd>This is used to define a hash check.</dd> 
<dt>field $NAME =&gt; $VAL</dt> 
 
<dt>field $NAME =&gt; $CHECK</dt> 
<dd>Specify a field check. This will check the hash key specified by $NAME and ensure it matches the value in $VAL. You can put any valid check in $VAL, such as the result of another call to &quot;array { ... }&quot;, DNE(), etc. <p><b>Note:</b> This function can only be used inside a hash builder sub, and must be called in void context.</p> </dd> 
<dt>all_keys($CHECK1, $CHECK2, ...)</dt> 
<dd>Add checks that apply to all keys. You can put this anywhere in the hash block, and can call it any number of times with any number of arguments.</dd> 
<dt>all_vals($CHECK1, $CHECK2, ...)</dt> 
 
<dt>all_values($CHECK1, $CHECK2, ...)</dt> 
<dd>Add checks that apply to all values. You can put this anywhere in the hash block, and can call it any number of times with any number of arguments.</dd> 
<dt><b>end()</b></dt> 
<dd>Enforce that no keys are found in the hash other than those specified. This is essentially the &quot;use strict&quot; of a hash check. This can be used anywhere in the hash builder, though typically it is placed at the end.</dd> 
<dt><b>etc()</b></dt> 
<dd>Ignore any extra keys found in the hash. This is the opposite of end(). This can be used anywhere in the hash builder, though typically it is placed at the end.</dd> 
<dt><b>DNE()</b></dt> 
<dd>This is a handy check that can be used with field() to ensure that a field (D)oes (N)ot (E)xist.  <pre>    field foo =&gt; DNE();
    </pre> </dd>
</dl> <h3>ARRAY BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    $check = array {
        # Uses the next index, in this case index 0;
        item 'a';
        # Gets index 1 automatically
        item 'b';
        # Specify the index
        item 2 =&gt; 'c';
        # We skipped index 3, which means we don't care what it is.
        item 4 =&gt; 'e';
        # Gets index 5.
        item 'f';
        # Remove any REMAINING items that contain 0-9.
        filter_items { grep {!m/[0-9]/} @_ };
        # Set checks that apply to all items. Can be done multiple times, and
        # each call can define multiple checks, all will be run.
        all_items match qr/a/, match qr/b/;
        all_items match qr/x/;
        # Of the remaining items (after the filter is applied) the next one
        # (which is now index 6) should be 'g'.
        item 6 =&gt; 'g';
        item 7 =&gt; DNE; # Ensure index 7 does not exist.
        end(); # Ensure no other indexes exist.
    };
</pre>
<dl> 
<dt>$check = array { ... }</dt> 
 
<dt>item $VAL</dt> 
 
<dt>item $CHECK</dt> 
 
<dt>item $IDX, $VAL</dt> 
 
<dt>item $IDX, $CHECK</dt> 
<dd>Add an expected item to the array. If $IDX is not specified it will automatically calculate it based on the last item added. You can skip indexes, which means you do not want them to be checked. <p>You can provide any value to check in $VAL, or you can provide any valid check object.</p> <p><b>Note:</b> Items MUST be added in order.</p> <p><b>Note:</b> This function can only be used inside an array, bag or subset builder sub, and must be called in void context.</p> </dd> 
<dt>filter_items { my @remaining = @_; ...; return @filtered }</dt> 
<dd>This function adds a filter, all items remaining in the array from the point the filter is reached will be passed into the filter sub as arguments, the sub should return only the items that should be checked. <p><b>Note:</b> This function can only be used inside an array builder sub, and must be called in void context.</p> </dd> 
<dt>all_items($CHECK1, $CHECK2, ...)</dt> 
<dd>Add checks that apply to all items. You can put this anywhere in the array block, and can call it any number of times with any number of arguments.</dd> 
<dt><b>end()</b></dt> 
<dd>Enforce that there are no indexes after the last one specified. This will not force checking of skipped indexes.</dd> 
<dt><b>etc()</b></dt> 
<dd>Ignore any extra items found in the array. This is the opposite of end(). This can be used anywhere in the array builder, though typically it is placed at the end.</dd> 
<dt><b>DNE()</b></dt> 
<dd>This is a handy check that can be used with item() to ensure that an index (D)oes (N)ot (E)xist.  <pre>    item 5 =&gt; DNE();
    </pre> </dd>
</dl> <h3>BAG BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    $check = bag {
        item 'a';
        item 'b';
        end(); # Ensure no other elements exist.
    };
</pre>
<p>A bag is like an array, but we don't care about the order of the items. In the example, $check would match both &quot;['a','b']&quot; and &quot;['b','a']&quot;.</p>
<dl> 
<dt>$check = bag { ... }</dt> 
 
<dt>item $VAL</dt> 
 
<dt>item $CHECK</dt> 
<dd>Add an expected item to the bag. <p>You can provide any value to check in $VAL, or you can provide any valid check object.</p> <p><b>Note:</b> This function can only be used inside an array, bag or subset builder sub, and must be called in void context.</p> </dd> 
<dt>all_items($CHECK1, $CHECK2, ...)</dt> 
<dd>Add checks that apply to all items. You can put this anywhere in the bag block, and can call it any number of times with any number of arguments.</dd> 
<dt><b>end()</b></dt> 
<dd>Enforce that there are no more items after the last one specified.</dd> 
<dt><b>etc()</b></dt> 
<dd>Ignore any extra items found in the array. This is the opposite of end(). This can be used anywhere in the bag builder, though typically it is placed at the end.</dd>
</dl> <h3>ORDERED SUBSET BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    $check = subset {
        item 'a';
        item 'b';
        item 'c';
        # Doesn't matter if the array has 'd', the check will skip past any
        # unknown items until it finds the next one in our subset.
        item 'e';
        item 'f';
    };
</pre>
<dl> 
<dt>$check = subset { ... }</dt> 
 
<dt>item $VAL</dt> 
 
<dt>item $CHECK</dt> 
<dd>Add an expected item to the subset. <p>You can provide any value to check in $VAL, or you can provide any valid check object.</p> <p><b>Note:</b> Items MUST be added in order.</p> <p><b>Note:</b> This function can only be used inside an array, bag or subset builder sub, and must be called in void context.</p> </dd>
</dl> <h3>META BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    my $check = meta {
        prop blessed =&gt; 'My::Module'; # Ensure value is blessed as our package
        prop reftype =&gt; 'HASH';       # Ensure value is a blessed hash
        prop isa     =&gt; 'My::Base';   # Ensure value is an instance of our class
        prop size    =&gt; 4;            # Check the number of hash keys
        prop this    =&gt; ...;          # Check the item itself
    };
</pre>
<dl> 
<dt>meta { ... }</dt> 
 
<dt>meta_check { ... }</dt> 
<dd>Build a meta check. If you are using Moose then the meta() function would conflict with the one exported by Moose, in such cases meta_check() is available. Neither is exported by default.</dd> 
<dt>prop $NAME =&gt; $VAL</dt> 
 
<dt>prop $NAME =&gt; $CHECK</dt> 
<dd>Check the property specified by $name against the value or check. <p>Valid properties are:</p> </dd>
</dl> <dl> 
<dt>'blessed'</dt> 
<dd>What package (if any) the thing is blessed as.</dd> 
<dt>'reftype'</dt> 
<dd>Reference type (if any) the thing is.</dd> 
<dt>'isa'</dt> 
<dd>What class the thing is an instance of.</dd> 
<dt>'this'</dt> 
<dd>The thing itself.</dd> 
<dt>'size'</dt> 
<dd>For array references this returns the number of elements. For hashes this returns the number of keys. For everything else this returns undef.</dd>
</dl>  <h3>OBJECT BUILDER</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>

<pre>    my $check = object {
        call foo =&gt; 1; # Call the 'foo' method, check the result.
        # Call the specified sub-ref as a method on the object, check the
        # result. This is useful for wrapping methods that return multiple
        # values.
        call sub { [ shift-&gt;get_list ] } =&gt; [...];
        # This can be used to ensure a method does not exist.
        call nope =&gt; DNE();
        # Check the hash key 'foo' of the underlying reference, this only works
        # on blessed hashes.
        field foo =&gt; 1;
        # Check the value of index 4 on the underlying reference, this only
        # works on blessed arrays.
        item 4 =&gt; 'foo';
        # Check the meta-property 'blessed' of the object.
        prop blessed =&gt; 'My::Module';
        # Check if the object is an instance of the specified class.
        prop isa =&gt; 'My::Base';
        # Ensure only the specified hash keys or array indexes are present in
        # the underlying hash. Has no effect on meta-property checks or method
        # checks.
        end();
    };
</pre>
<dl> 
<dt>$check = object { ... }</dt> 
<dd>Specify an object check for use in comparisons.</dd> 
<dt>call $METHOD_NAME =&gt; $RESULT</dt> 
 
<dt>call $METHOD_NAME =&gt; $CHECK</dt> 
 
<dt>call [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT</dt> 
 
<dt>call [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK</dt> 
 
<dt>call sub { ... }, $RESULT</dt> 
 
<dt>call sub { ... }, $CHECK</dt> 
<dd>Call the specified method (or coderef) and verify the result. If you pass an arrayref, the first element must be the method name, the others are the arguments it will be called with. <p>The coderef form is useful if you need to do something more complex.</p>  <pre>    my $ref = sub {
      local $SOME::GLOBAL::THING = 3;
      return [shift-&gt;get_values_for('thing')];
    };
    call $ref =&gt; ...;
    </pre> </dd> 
<dt>call_list $METHOD_NAME =&gt; $RESULT</dt> 
 
<dt>call_list $METHOD_NAME =&gt; $CHECK</dt> 
 
<dt>call_list [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT</dt> 
 
<dt>call_list [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK</dt> 
 
<dt>call_list sub { ... }, $RESULT</dt> 
 
<dt>call_list sub { ... }, $CHECK</dt> 
<dd>Same as &quot;call&quot;, but the method is invoked in list context, and the result is always an arrayref.  <pre>    call_list get_items =&gt; [ ... ];
    </pre> </dd> 
<dt>call_hash $METHOD_NAME =&gt; $RESULT</dt> 
 
<dt>call_hash $METHOD_NAME =&gt; $CHECK</dt> 
 
<dt>call_hash [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT</dt> 
 
<dt>call_hash [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK</dt> 
 
<dt>call_hash sub { ... }, $RESULT</dt> 
 
<dt>call_hash sub { ... }, $CHECK</dt> 
<dd>Same as &quot;call&quot;, but the method is invoked in list context, and the result is always a hashref. This will warn if the method returns an odd number of values.  <pre>    call_hash get_items =&gt; { ... };
    </pre> </dd> 
<dt>field $NAME =&gt; $VAL</dt> 
<dd>Works just like it does for hash checks.</dd> 
<dt>item $VAL</dt> 
 
<dt>item $IDX, $VAL</dt> 
<dd>Works just like it does for array checks.</dd> 
<dt>prop $NAME =&gt; $VAL</dt> 
 
<dt>prop $NAME =&gt; $CHECK</dt> 
<dd>Check the property specified by $name against the value or check. <p>Valid properties are:</p> </dd>
</dl> <dl> 
<dt>'blessed'</dt> 
<dd>What package (if any) the thing is blessed as.</dd> 
<dt>'reftype'</dt> 
<dd>Reference type (if any) the thing is.</dd> 
<dt>'isa'</dt> 
<dd>What class the thing is an instance of.</dd> 
<dt>'this'</dt> 
<dd>The thing itself.</dd> 
<dt>'size'</dt> 
<dd>For array references this returns the number of elements. For hashes this returns the number of keys. For everything else this returns undef.</dd>
</dl> 
<dl> 
<dt><b>DNE()</b></dt> 
<dd>Can be used with &quot;item&quot;, or &quot;field&quot; to ensure the hash field or array index does not exist. Can also be used with &quot;call&quot; to ensure a method does not exist.</dd> 
<dt><b>end()</b></dt> 
<dd>Turn on strict array/hash checking, ensuring that no extra keys/indexes are present.</dd> 
<dt><b>etc()</b></dt> 
<dd>Ignore any extra items found in the hash/array. This is the opposite of end(). This can be used anywhere in the builder, though typically it is placed at the end.</dd>
</dl> <h3>EVENT BUILDERS</h3>
<p><b>Note: None of these are exported by default. You need to request them.</b></p>
<p>Check that we got an event of a specified type:</p>

<pre>    my $check = event 'Ok';
</pre>
<p>Check for details about the event:</p>

<pre>    my $check = event Ok =&gt; sub {
        # Check for a failure
        call pass =&gt; 0;
        # Effective pass after TODO/SKIP are accounted for.
        call effective_pass =&gt; 1;
        # Check the diagnostics
        call diag =&gt; [ match qr/Failed test foo/ ];
        # Check the file the event reports to
        prop file =&gt; 'foo.t';
        # Check the line number the event reports to
        prop line =&gt; '42';
        # You can check the todo/skip values as well:
        prop skip =&gt; 'broken';
        prop todo =&gt; 'fixme';
        # Thread-id and process-id where event was generated
        prop tid =&gt; 123;
        prop pid =&gt; 123;
    };
</pre>
<p>You can also provide a fully qualified event package with the '+' prefix:</p>

<pre>    my $check = event '+My::Event' =&gt; sub { ... }
</pre>
<p>You can also provide a hashref instead of a sub to directly check hash values of the event:</p>

<pre>    my $check = event Ok =&gt; { pass =&gt; 1, ... };
</pre>
<p><i>USE IN OTHER BUILDERS</i></p>
<p>You can use these all in other builders, simply use them in void context to have their value(s) appended to the build.</p>

<pre>    my $check = array {
        event Ok =&gt; { ... };
        event Note =&gt; { ... };
        fail_events Ok =&gt; { pass =&gt; 0 };
        # Get a Diag for free.
    };
</pre>
<p><i>SPECIFICS</i></p>
<dl> 
<dt>$check = event $TYPE;</dt> 
 
<dt>$check = event $TYPE =&gt; sub { ... };</dt> 
 
<dt>$check = event $TYPE =&gt; { ... };</dt> 
<dd>This works just like an object builder. In addition to supporting everything the object check supports, you also have to specify the event type, and many extra meta-properties are available. <p>Extra properties are:</p> </dd>
</dl> <dl> 
<dt>'file'</dt> 
<dd>File name to which the event reports (for use in diagnostics).</dd> 
<dt>'line'</dt> 
<dd>Line number to which the event reports (for use in diagnostics).</dd> 
<dt>'package'</dt> 
<dd>Package to which the event reports (for use in diagnostics).</dd> 
<dt>'subname'</dt> 
<dd>Sub that was called to generate the event (example: ok()).</dd> 
<dt>'skip'</dt> 
<dd>Set to the skip value if the result was generated by skipping tests.</dd> 
<dt>'todo'</dt> 
<dd>Set to the todo value if TODO was set when the event was generated.</dd> 
<dt>'trace'</dt> 
<dd>The &quot;at file foo.t line 42&quot; string that will be used in diagnostics.</dd> 
<dt>'tid'</dt> 
<dd>Thread ID in which the event was generated.</dd> 
<dt>'pid'</dt> 
<dd>Process ID in which the event was generated.</dd>
</dl> <p><b>NOTE</b>: Event checks have an implicit etc() added. This means you need to use end() if you want to fail on unexpected hash keys or array indexes. This implicit etc() extends to all forms, including builder, hashref, and no argument.</p> <dl> 
<dt>@checks = fail_events $TYPE;</dt> 
 
<dt>@checks = fail_events $TYPE =&gt; sub { ... };</dt> 
 
<dt>@checks = fail_events $TYPE =&gt; { ... };</dt> 
<dd>Just like event() documented above. The difference is that this produces two events, the one you specify, and a &quot;Diag&quot; after it. There are no extra checks in the Diag. <p>Use this to validate a simple failure where you do not want to be bothered with the default diagnostics. It only adds a single Diag check, so if your failure has custom diagnostics you will need to add checks for them.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
