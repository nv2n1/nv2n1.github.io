---
title: "Test2::Require(3)"
name: "test2-require"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require/"
description: "Test2::Require – Base class and documentation for skip-unless type test packages."
---

<p>Test2::Require – Base class and documentation for skip-unless type test packages.</p> <h2>DESCRIPTION</h2>
<p>Test2::Require::* packages are packages you load to ensure your test file is skipped unless a specific requirement is met. Modules in this namespace may subclass Test2::Require if they wish, but it is not strictly necessary to do so.</p> <h2>HOW DO I WRITE A 'REQUIRE' MODULE?</h2> <h3>AS A SUBCLASS</h3>
<pre>    package Test2::Require::Widget;
    use strict;
    use warnings;
    use base 'Test2::Require';
    sub HAVE_WIDGETS { ... };
    sub skip {
        my $class = shift;
        my @import_args = @_;
        if (HAVE_WIDGETS()) {
            # We have widgets, do not skip
            return undef;
        }
        else {
            # No widgets, skip the test
            return &quot;Skipped because there are no widgets&quot; unless HAVE_WIDGETS();
        }
    }
    1;
</pre>
<p>A subclass of Test2::Require simply needs to implement a skip() method. This method will receive all import arguments. This method should return undef if the test should run, and should return a reason for skipping if the test should be skipped.</p> <h3>STAND-ALONE</h3>
<p>If you do not wish to subclass Test2::Require then you should write an import() method:</p>

<pre>    package Test2::Require::Widget;
    use strict;
    use warnings;
    use Test2::API qw/context/;
    sub HAVE_WIDGETS { ... };
    sub import {
        my $class = shift;
        # Have widgets, should run.
        return if HAVE_WIDGETS();
        # Use the context object to create the event
        my $ctx = context();
        $ctx-&gt;plan(0, SKIP =&gt; &quot;Skipped because there are no widgets&quot;);
        $ctx-&gt;release;
    }
    1;
</pre> <h2>SOURCE</h2>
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
