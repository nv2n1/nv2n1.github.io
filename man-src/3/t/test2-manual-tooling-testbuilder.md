---
title: "Test2::Manual::Tooling::TestBuilder(3)"
name: "test2-manual-tooling-testbuilder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-testbuilder/"
description: "Test2::Manual::Tooling::TestBuilder – This section maps Test::Builder methods to Test2 concepts."
---

<p>Test2::Manual::Tooling::TestBuilder – This section maps Test::Builder methods to Test2 concepts.</p> <h2>DESCRIPTION</h2>
<p>With Test::Builder tools were encouraged to use methods on the Test::Builder singleton object. Test2 has a different approach, every tool should get a new Test2::API::Context object, and call methods on that. This document maps several concepts from Test::Builder to Test2.</p> <h2>CONTEXT</h2>
<p>First thing to do, stop using the Test::Builder singleton, in fact stop using or even loading Test::Builder. Instead of Test::Builder each tool you write should follow this template:</p>

<pre>    use Test2::API qw/context/;
    sub my_tool {
        my $ctx  = context();
        ... do work ...
        $ctx-&gt;ok(1, &quot;a passing assertion&quot;);
        $ctx-&gt;release;
        return $whatever;
    }
</pre>
<p>The original Test::Builder style was this:</p>

<pre>    use Test::Builder;
    my $tb = Test::Builder-&gt;new; # gets the singleton
    sub my_tool {
        ... do work ...
        $tb-&gt;ok(1, &quot;a passing assertion&quot;);
        return $whatever;
    }
</pre> <h2>TEST BUILDER METHODS</h2>
<dl> 
<dt>$tb-&gt;BAIL_OUT($reason)</dt> 
<dd>The context object has a 'bail' method:  <pre>    $ctx-&gt;bail($reason)
    </pre> </dd> 
<dt>$tb-&gt;diag($string)</dt> 
 
<dt>$tb-&gt;note($string)</dt> 
<dd>The context object has diag and note methods:  <pre>    $ctx-&gt;diag($string);
    $ctx-&gt;note($string);
    </pre> </dd> 
<dt>$tb-&gt;done_testing</dt> 
<dd>The context object has a done_testing method:  <pre>    $ctx-&gt;done_testing;
    </pre> <p>Unlike the Test::Builder version, no arguments are allowed.</p> </dd> 
<dt>$tb-&gt;like</dt> 
 
<dt>$tb-&gt;unlike</dt> 
<dd>These are not part of context, instead look at Test2::Compare and Test2::Tools::Compare.</dd> 
<dt>$tb-&gt;ok($bool, $name)</dt> 
<dd> <pre>    # Preferred
    $ctx-&gt;pass($name);
    $ctx-&gt;fail($name, @diag);
    # Discouraged, but supported:
    $ctx-&gt;ok($bool, $name, \@failure_diags)
    </pre> </dd> 
<dt>$tb-&gt;subtest</dt> 
<dd>use the Test2::API::run_subtest() function instead. See Test2::API for documentation.</dd> 
<dt>$tb-&gt;todo_start</dt> 
 
<dt>$tb-&gt;todo_end</dt> 
<dd>See Test2::Tools::Todo instead.</dd> 
<dt>$tb-&gt;output, $tb-&gt;failure_output, and $tb-&gt;todo_output</dt> 
<dd>These are handled via formatters now. See Test2::Formatter and Test2::Formatter::TAP.</dd>
</dl> <h2>LEVEL</h2>
<p>Test::Builder had the $Test::Builder::Level variable that you could modify in order to set the stack depth. This was useful if you needed to nest tools and wanted to make sure your file and line number were correct. It was also frustrating and prone to errors. Some people never even discovered the level variable and always had incorrect line numbers when their tools would fail.</p>
<p>Test2 uses the context system, which solves the problem a better way. The top-most tool get a context, and holds on to it until it is done. Any tool nested under the first will find and use the original context instead of generating a new one. This means the level problem is solved for free, no variables to mess with.</p>
<p>Test2 is also smart enough to honor $Test::Builder::Level if it is set.</p> <h2>TODO</h2>
<p>Test::Builder used the $TODO package variable to set the TODO state. This was confusing, and easy to get wrong. See Test2::Tools::Todo for the modern way to accomplish a TODO state.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
