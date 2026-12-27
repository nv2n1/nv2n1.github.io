---
title: "Test2::Tools::ClassicCompare(3)"
name: "test2-tools-classiccompare"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-classiccompare/"
description: "Test2::Tools::ClassicCompare – Classic (Test::More style) comparison tools."
---

<p>Test2::Tools::ClassicCompare – Classic (Test::More style) comparison tools.</p> <h2>DESCRIPTION</h2>
<p>This provides comparison functions that behave like they did in Test::More, unlike the Test2::Tools::Compare plugin which has modified them.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::ClassicCompare qw/is is_deeply isnt like unlike cmp_ok/;
    is($got, $expect, "These are the same when stringified");
    isnt($got, $unexpected, "These are not the same when stringified");
    like($got, qr/.../, "'got' matches the pattern");
    unlike($got, qr/.../, "'got' does not match the pattern");
    is_deeply($got, $expect, "These structures are same when checked deeply");
    cmp_ok($GOT, $OP, $WANT, 'Compare these items using the specified operatr');</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$bool = is($got, $expect)</dt> 
 
<dt>$bool = is($got, $expect, $name)</dt> 
 
<dt>$bool = is($got, $expect, $name, @diag)</dt> 
<dd>This does a string comparison of the two arguments. If the two arguments are the same after stringification the test passes. The test will also pass if both arguments are undef. <p>The test $name is optional.</p> <p>The test @diag is optional, it is extra diagnostics messages that will be displayed if the test fails. The diagnostics are ignored if the test passes.</p> <p>It is important to note that this tool considers &quot;1&quot; and &quot;1.0&quot; to not be equal as it uses a string comparison.</p> <p>See Test2::Tools::Compare if you want an is() function that tries to be smarter for you.</p> </dd> 
<dt>$bool = isnt($got, $dont_expect)</dt> 
 
<dt>$bool = isnt($got, $dont_expect, $name)</dt> 
 
<dt>$bool = isnt($got, $dont_expect, $name, @diag)</dt> 
<dd>This is the inverse of is(), it passes when the strings are not the same.</dd> 
<dt>$bool = like($got, $pattern)</dt> 
 
<dt>$bool = like($got, $pattern, $name)</dt> 
 
<dt>$bool = like($got, $pattern, $name, @diag)</dt> 
<dd>Check if $got matches the specified pattern. Will fail if it does not match. <p>The test $name is optional.</p> <p>The test @diag is optional. It contains extra diagnostics messages that will be displayed if the test fails. The diagnostics are ignored if the test passes.</p> </dd> 
<dt>$bool = unlike($got, $pattern)</dt> 
 
<dt>$bool = unlike($got, $pattern, $name)</dt> 
 
<dt>$bool = unlike($got, $pattern, $name, @diag)</dt> 
<dd>This is the inverse of like(). This will fail if $got matches $pattern.</dd> 
<dt>$bool = is_deeply($got, $expect)</dt> 
 
<dt>$bool = is_deeply($got, $expect, $name)</dt> 
 
<dt>$bool = is_deeply($got, $expect, $name, @diag)</dt> 
<dd>This does a deep check, comparing the structures in $got with those in $expect. It will recurse into hashrefs, arrayrefs, and scalar refs. All other values will be stringified and compared as strings. It is important to note that this tool considers &quot;1&quot; and &quot;1.0&quot; to not be equal as it uses a string comparison. <p>This is the same as Test2::Tools::Compare::is().</p> </dd> 
<dt>cmp_ok($got, $op, $expect)</dt> 
 
<dt>cmp_ok($got, $op, $expect, $name)</dt> 
 
<dt>cmp_ok($got, $op, $expect, $name, @diag)</dt> 
<dd>Compare $got to $expect using the operator specified in $op. This is effectively an &quot;eval &quot;\$got $op \$expect&quot;&quot; with some other stuff to make it more sane. This is useful for comparing numbers, overloaded objects, etc. <p><b>Overloading Note:</b> Your input is passed as-is to the comparison. If the comparison fails between two overloaded objects, the diagnostics will try to show you the overload form that was used in comparisons. It is possible that the diagnostics will be wrong, though attempts have been made to improve them since Test::More.</p> <p><b>Exceptions:</b> If the comparison results in an exception then the test will fail and the exception will be shown.</p> <p>cmp_ok() has an internal list of operators it supports. If you provide an unsupported operator it will issue a warning. You can add operators to the %Test2::Tools::ClassicCompare::OPS hash, the key should be the operator, and the value should either be 'str' for string comparison operators, 'num' for numeric operators, or any other true value for other operators.</p> <p>Supported operators:</p> </dd>
</dl> <dl> 
<dt>== (num)</dt> 
 
<dt>!= (num)</dt> 
 
<dt>&gt;= (num)</dt> 
 
<dt>&lt;= (num)</dt> 
 
<dt>&gt; (num)</dt> 
 
<dt>&lt; (num)</dt> 
 
<dt>&lt;=&gt; (num)</dt> 
 
<dt>eq (str)</dt> 
 
<dt>ne (str)</dt> 
 
<dt>gt (str)</dt> 
 
<dt>lt (str)</dt> 
 
<dt>ge (str)</dt> 
 
<dt>le (str)</dt> 
 
<dt>cmp (str)</dt> 
 
<dt>!~ (str)</dt> 
 
<dt>=~ (str)</dt> 
 
<dt>&amp;&amp;</dt> 
 
<dt>||</dt> 
 
<dt>xor</dt> 
 
<dt>or</dt> 
 
<dt>and</dt> 
 
<dt>//</dt> 
 
<dt>&amp;</dt> 
 
<dt>|</dt> 
 
<dt>~~</dt> 

</dl>  <h2>SOURCE</h2>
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
