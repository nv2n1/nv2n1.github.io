---
title: "Test2::Manual::Tooling::Nesting(3)"
name: "test2-manual-tooling-nesting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-nesting/"
description: "Test2::Manual::Tooling::Nesting – Tutorial for using other tools within your own."
---

<p>Test2::Manual::Tooling::Nesting – Tutorial for using other tools within your own.</p> <h2>DESCRIPTION</h2>
<p>Sometimes you find yourself writing the same test pattern over and over, in such cases you may want to encapsulate the logic in a new test function that calls several tools together. This sounds easy enough, but can cause headaches if not done correctly.</p> <h2>NAIVE WAY</h2>
<p>Lets say you find yourself writing the same test pattern over and over for multiple objects:</p>

<pre>    my $obj1 = $class1-&gt;new;
    is($obj1-&gt;foo, 'foo', &quot;got foo&quot;);
    is($obj1-&gt;bar, 'bar', &quot;got bar&quot;);
    my $obj2 = $class1-&gt;new;
    is($obj2-&gt;foo, 'foo', &quot;got foo&quot;);
    is($obj2-&gt;bar, 'bar', &quot;got bar&quot;);
    ... 10x more times for classes 2-12
</pre>
<p>The naive way to do this is to write a check_class() function like this:</p>

<pre>    sub check_class {
        my $class = shift;
        my $obj = $class-&gt;new;
        is($obj-&gt;foo, 'foo', &quot;got foo&quot;);
        is($obj-&gt;bar, 'bar', &quot;got bar&quot;);
    }
    check_class($class1);
    check_class($class2);
    check_class($class3);
    ...
</pre>
<p>This will appear to work fine, and you might not notice any problems, <i>so long as the tests are passing.</i></p> <h3>WHATS WRONG WITH IT?</h3>
<p>The problems with the naive approach become obvious if things start to fail. The diagnostics that tell you what file and line the failure occurred on will be wrong. The failure will be reported to the line <i>inside</i> &quot;check_class&quot;, not to the line where check_class() was called. This is problem because it leaves you with no idea which class is failing.</p> <h3>HOW TO FIX IT</h3>
<p>Luckily this is extremely easy to fix. You need to acquire a context object at the start of your function, and release it at the end... yes it is that simple.</p>

<pre>    use Test2::API qw/context/;
    sub check_class {
        my $class = shift;
        my $ctx = context();
        my $obj = $class-&gt;new;
        is($obj-&gt;foo, 'foo', &quot;got foo&quot;);
        is($obj-&gt;bar, 'bar', &quot;got bar&quot;);
        $ctx-&gt;release;
    }
</pre>
<p>See, that was easy. With these 2 additional lines we know have proper file+line reporting. The nested tools will find the context we acquired here, and know to use its file and line numbers.</p>
<p><i>THE OLD WAY (DO NOT DO THIS ANYMORE)</i></p>
<p>With Test::Builder there was a global variables called $Test::Builder::Level which helped solve this problem:</p>

<pre>    sub check_class {
        my $class = shift;
        local $Test::Builder::Level = $Test::Builder::Level + 1;
        my $obj = $class-&gt;new;
        is($obj-&gt;foo, 'foo', &quot;got foo&quot;);
        is($obj-&gt;bar, 'bar', &quot;got bar&quot;);
    }
</pre>
<p>This variable worked well enough (and will still work) but was not very discoverable. Another problem with this variable is that it becomes cumbersome if you have a more deeply nested code structure called the nested tools, you might need to count stack frames, and hope they never change due to a third party module. The context solution has no such caveats.</p> <h2>SEE ALSO</h2>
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
