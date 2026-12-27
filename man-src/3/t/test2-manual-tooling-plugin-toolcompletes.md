---
title: "Test2::Manual::Tooling::Plugin::ToolCompletes(3)"
name: "test2-manual-tooling-plugin-toolcompletes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-plugin-toolcompletes/"
description: "Test2::Manual::Tooling::Plugin::ToolCompletes – How to add behaviors that occur when a tool completes work."
---

<p>Test2::Manual::Tooling::Plugin::ToolCompletes – How to add behaviors that occur when a tool completes work.</p> <h2>DESCRIPTION</h2>
<p>This tutorial helps you understand how to add behaviors that occur when a tool is done with its work. All tools need to acquire and then release a context, for this tutorial we make use of the release hooks that are called every time a tool releases the context object.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Plugin::MyPlugin;
    use Test2::API qw{test2_add_callback_context_release};
    sub import {
        my $class = shift;
        test2_add_callback_context_release(sub {
            my $ctx_ref = shift;
            print &quot;Context was released\n&quot;;
        });
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>use Test2::API qw{test2_add_callback_context_release};</dt> 
<dd>This imports the test2_add_callback_context_release() callback.</dd> 
<dt>test2_add_callback_context_release(sub { ... })</dt> 
 
<dt>my $ctx_ref = shift</dt> 
<dd>The coderefs for <b>test2_add_callback_context_release()</b> will receive exactly 1 argument, the context being released.</dd> 
<dt>print &quot;Context was released\n&quot;</dt> 
<dd>Print a notification whenever the context is released.</dd>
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
