---
title: "Test2::Compare(3)"
name: "test2-compare"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare/"
description: "Test2::Compare – Test2 extension for writing deep comparison tools."
---

<p>Test2::Compare – Test2 extension for writing deep comparison tools.</p> <h2>DESCRIPTION</h2>
<p>This library is the driving force behind deep comparison tools such as Test2::Tools::Compare::is() and Test2::Tools::ClassicCompare::is_deeply().</p> <h2>SYNOPSIS</h2>
<pre><code>    package Test2::Tools::MyCheck;
    use Test2::Compare::MyCheck;
    use Test2::Compare qw/compare/;
    sub MyCheck {
        my ($got, $exp, $name, @diag) = @_;
        my $ctx = context();
        my $delta = compare($got, $exp, \&amp;convert);
        if ($delta) {
            $ctx-&gt;fail($name, $delta-&gt;diag, @diag);
        }
        else {
            $ctx-&gt;ok(1, $name);
        }
        $ctx-&gt;release;
        return !$delta;
    }
    sub convert {
        my $thing = shift;
        return $thing if blessed($thing) &amp;&amp; $thing-&gt;isa('Test2::Compare::MyCheck');
        return Test2::Compare::MyCheck-&gt;new(stuff =&gt; $thing);
    }</code></pre><p>See Test2::Compare::Base for details about writing a custom check.</p><h2>EXPORTS</h2>
<dl> 
<dt>$delta = compare($got, $expect, \&amp;convert)</dt> 
<dd>This will compare the structures in $got with those in $expect, The convert sub should convert vanilla structures inside $expect into checks. If there are differences in the structures they will be reported back as an Test2::Compare::Delta tree.</dd> 
<dt>$build = <b>get_build()</b></dt> 
<dd>Get the current global build, if any.</dd> 
<dt>push_build($build)</dt> 
<dd>Set the current global build.</dd> 
<dt>$build = pop_build($build)</dt> 
<dd>Unset the current global build. This will throw an exception if the build passed in is different from the current global.</dd> 
<dt>build($class, sub { ... })</dt> 
<dd>Run the provided codeblock with a new instance of $class as the current build. Returns the new build.</dd> 
<dt>$check = convert($thing)</dt> 
 
<dt>$check = convert($thing, $config)</dt> 
<dd>This convert function is used by strict_convert() and relaxed_convert() under the hood. It can also be used as the basis for other convert functions. <p>If you want to use it with a custom configuration you should wrap it in another sub like so:</p>  <pre>    sub my_convert {
        my $thing_to_convert = shift;
        return convert(
            $thing_to_convert,
            { ... }
        );
    }
    </pre> <p>Or the short variant:</p>  <pre>    sub my_convert { convert($_[0], { ... }) }
    </pre> <p>There are several configuration options, here they are with the default setting listed first:</p> </dd>
</dl> <dl> 
<dt>implicit_end =&gt; 1</dt> 
<dd>This option toggles array/hash boundaries. If this is true then no extra hash keys or array indexes will be allowed. This setting affects generated compare objects as well as any passed in.</dd> 
<dt>use_regex =&gt; 1</dt> 
<dd>This option toggles regex matching. When true (default) regexes are converted to checks such that values must match the regex. When false regexes will be compared to see if they are identical regexes.</dd> 
<dt>use_code =&gt; 0</dt> 
<dd>This option toggles code matching. When false (default) coderefs in structures must be the same coderef as specified. When true coderefs will be run to verify the value being checked.</dd>
</dl> 
<dl> 
<dt>$check = strict_convert($thing)</dt> 
<dd>Convert $thing to an Test2::Compare::* object. This will behave strictly which means it uses these settings:</dd>
</dl> <dl> 
<dt>implicit_end =&gt; 1</dt> 
<dd>Array bounds will be checked when this object is used in a comparison. No unexpected hash keys can be present.</dd> 
<dt>use_code =&gt; 0</dt> 
<dd>Sub references will be compared as refs (IE are these sub refs the same ref?)</dd> 
<dt>use_regex =&gt; 0</dt> 
<dd>Regexes will be compared directly (IE are the regexes the same?)</dd>
</dl> 
<dl> 
<dt>$compare = relaxed_convert($thing)</dt> 
<dd>Convert $thing to an Test2::Compare::* object. This will be relaxed which means it uses these settings:</dd>
</dl> <dl> 
<dt>implicit_end =&gt; 0</dt> 
<dd>Array bounds will not be checked when this object is used in a comparison. Unexpected hash keys can be present.</dd> 
<dt>use_code =&gt; 1</dt> 
<dd>Sub references will be run to verify a value.</dd> 
<dt>use_regex =&gt; 1</dt> 
<dd>Values will be checked against any regexes provided.</dd>
</dl>  <h2>WRITING A VARIANT OF IS/LIKE</h2>
<pre>    use Test2::Compare qw/compare convert/;
    sub my_like($$;$@) {
        my ($got, $exp, $name, @diag) = @_;
        my $ctx = context();
        # A custom converter that does the same thing as the one used by like()
        my $convert = sub {
            my $thing = shift;
            return convert(
                $thing,
                {
                    implicit_end =&gt; 0,
                    use_code     =&gt; 1,
                    use_regex    =&gt; 1,
                }
            );
        };
        my $delta = compare($got, $exp, $convert);
        if ($delta) {
            $ctx-&gt;fail($name, $delta-&gt;diag, @diag);
        }
        else {
            $ctx-&gt;ok(1, $name);
        }
        $ctx-&gt;release;
        return !$delta;
    }
</pre>
<p>The work of a comparison tool is done by 3 entities:</p>
<dl> 
<dt><b>compare()</b></dt> 
<dd>The compare() function takes the structure you got, the specification you want to check against, and a &quot;\&amp;convert&quot; sub that will convert anything that is not an instance of an Test2::Compare::Base subclass into one. <p>This tool will use the &quot;\&amp;convert&quot; function on the specification, and then produce an Test2::Compare::Delta structure that outlines all the ways the structure you got deviates from the specification.</p> </dd> 
<dt>\&amp;convert</dt> 
<dd>Converts anything that is not an instance of an Test2::Compare::Base subclass, and turns it into one. The objects this produces are able to check that a structure matches a specification.</dd> 
<dt>$delta</dt> 
<dd>An instance of Test2::Compare::Delta is ultimately returned. This object represents all the ways in with the structure you got deviated from the specification. The delta is a tree and may contain child deltas for nested structures. <p>The delta is capable of rendering itself as a table, use &quot;@lines = $delta-&gt;diag&quot; to get the table (lines in @lines will not be terminated with &quot;\n&quot;).</p> </dd>
</dl>
<p>The convert() function provided by this package contains all the specification behavior of like() and is(). It is intended to be wrapped in a sub that passes in a configuration hash, which allows you to control the behavior.</p>
<p>You are free to write your own &quot;$check = compare($thing)&quot; function, it just needs to accept a single argument, and produce a single instance of an Test2::Compare::Base subclass.</p> <h2>SOURCE</h2>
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
