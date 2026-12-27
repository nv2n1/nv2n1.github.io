---
title: "Test2::Manual::Tooling::Plugin::ToolStarts(3)"
name: "test2-manual-tooling-plugin-toolstarts"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-plugin-toolstarts/"
description: "Test2::Manual::Tooling::Plugin::ToolStarts – How to add behaviors that occur when a tool starts work."
---

<p>Test2::Manual::Tooling::Plugin::ToolStarts – How to add behaviors that occur when a tool starts work.</p> <h2>DESCRIPTION</h2>
<p>This tutorial will help you write plugins that have behavior when a tool starts. All tools should start by acquiring a context object. This tutorial shows you the hooks you can use to take advantage of the context acquisition.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Plugin::MyPlugin;
    use Test2::API qw{
        test2_add_callback_context_init
        test2_add_callback_context_acquire
    };
    sub import {
        my $class = shift;
        # Let us know every time a tool requests a context, and give us a
        # chance to modify the parameters before we find it.
        test2_add_callback_context_acquire(sub {
            my $params_ref = shift;
            print &quot;A tool has requested the context\n&quot;;
        });
        # Callback every time a new context is created, not called if an
        # existing context is found.
        test2_add_callback_context_init(sub {
            my $ctx_ref = shift;
            print &quot;A new context was created\n&quot;;
        });
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>use Test2::API qw{test2_add_callback_context_init test2_add_callback_context_acquire};</dt> 
<dd>This imports the test2_add_callback_context_init() and test2_add_callback_context_acquire() callbacks.</dd> 
<dt>test2_add_callback_context_acquire(sub { ... })</dt> 
<dd>This is where we add our callback for context acquisition. Every time Test2::API::context() is called the callback will be run.</dd> 
<dt>my $params_ref = shift</dt> 
<dd>In the <b>test2_add_callback_context_acquire()</b> callbacks we get exactly 1 argument, a reference to the parameters that context() will use to find the context.</dd> 
<dt>print &quot;A tool has requested the context\n&quot;</dt> 
<dd>Print a notification whenever a tool asks for a context.</dd> 
<dt>test2_add_callback_context_init(sub { ... })</dt> 
<dd>Add our context init callback. These callbacks are triggered whenever a completely new context is created. This is not called if an existing context is found. In short this only fires off for the top level tool, not nested tools.</dd> 
<dt>my $ctx_ref = shift</dt> 
<dd>The coderefs for <b>test2_add_callback_context_init()</b> will receive exactly 1 argument, the newly created context.</dd> 
<dt>print &quot;A new context was created\n&quot;</dt> 
<dd>Print a notification whenever a new context is created.</dd>
</dl> <h2>SEE ALSO</h2>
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
