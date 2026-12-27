---
title: "Test2::Manual::Tooling::Plugin::TestingDone(3)"
name: "test2-manual-tooling-plugin-testingdone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-plugin-testingdone/"
description: "Test2::Manual::Tooling::Plugin::TestingDone – Run code when the test file is finished, or when done_testing is called."
---

<p>Test2::Manual::Tooling::Plugin::TestingDone – Run code when the test file is finished, or when done_testing is called.</p> <h2>DESCRIPTION</h2>
<p>This is a way to add behavior to the end of a test file. This code is run either when <b>done_testing()</b> is called, or when the test file has no more run-time code to run.</p>
<p>When triggered by <b>done_testing()</b> this will be run BEFORE the plan is calculated and sent. This means it IS safe to make test assertions in this callback.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Plugin::MyPlugin;
    use Test2::API qw{test2_add_callback_testing_done};
    sub import {
        my $class = shift;
        test2_add_callback_testing_done(sub {
            ok(!$some_global, '$some_global was not set');
            print &quot;The test file is done, or done_testing was just called\n&quot;
        });
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>use Test2::API qw{test2_add_callback_testing_done};</dt> 
<dd>This imports the test2_add_callback_testing_done() callback.</dd> 
<dt>test2_add_callback_testing_done(sub { ... });</dt> 
<dd>This adds our callback to be called when testing is done.</dd> 
<dt>ok(!$some_global, '$some_global was not set')</dt> 
<dd>It is safe to make assertions in this type of callback. This code simply asserts that some global was never set over the course of the test.</dd> 
<dt>print &quot;The test file is done, or done_testing was just called\n&quot;</dt> 
<dd>This prints a message when the callback is run.</dd>
</dl> <h2>UNDER THE HOOD</h2>
<p>Before <b>test2_add_callback_testing_done()</b> this kind of thing was still possible, but it was hard to get right, here is the code to do it:</p>

<pre>    test2_add_callback_post_load(sub {
        my $stack = test2_stack();
        # Insure we have at least one hub, but we do not necessarily want the
        # one this returns.
        $stack-&gt;top;
        # We want the root hub, not the top one.
        my ($root) = Test2::API::test2_stack-&gt;all;
        # Make sure the hub does not believe nothing has happened.
        $root-&gt;set_active(1);
        # Now we can add our follow-up code
        $root-&gt;follow_up(sub {
            # Your callback code here
        });
    });
</pre> <h2>SEE ALSO</h2>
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
