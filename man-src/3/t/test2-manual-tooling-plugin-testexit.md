---
title: "Test2::Manual::Tooling::Plugin::TestExit(3)"
name: "test2-manual-tooling-plugin-testexit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-plugin-testexit/"
description: "Test2::Manual::Tooling::Plugin::TestExit – How to safely add pre-exit behaviors."
---

<p>Test2::Manual::Tooling::Plugin::TestExit – How to safely add pre-exit behaviors.</p> <h2>DESCRIPTION</h2>
<p>This describes the correct/safe way to add pre-exit behaviors to tests via a custom plugin.</p>
<p>The naive way to attempt this would be to add an &quot;END { ... }&quot; block. That can work, and may not cause problems.... On the other hand there are a lot of ways that can bite you. Describing all the potential problems of an END block, and how it might conflict with Test2 (Which has its own END block) is beyond the scope of this document.</p> <h2>COMPLETE CODE UP FRONT</h2>
<pre>    package Test2::Plugin::MyPlugin;
    use Test2::API qw{test2_add_callback_exit};
    sub import {
        my $class = shift;
        test2_add_callback_exit(sub {
            my ($ctx, $orig_code, $new_exit_code_ref) = @_;
            return if $orig_code == 42;
            $$new_exit_code_ref = 42;
        });
    }
    1;
</pre> <h2>LINE BY LINE</h2>
<dl> 
<dt>use Test2::API qw{test2_add_callback_exit};</dt> 
<dd>This imports the &quot;(test2_add_callback_exit)&quot; callback.</dd> 
<dt>test2_add_callback_exit(sub { ... });</dt> 
<dd>This adds our callback to be called before exiting.</dd> 
<dt>my ($ctx, $orig_code, $new_exit_code_ref) = @_</dt> 
<dd>The callback gets 3 arguments. First is a context object you may use. The second is the original exit code of the &quot;END&quot; block Test2 is using. The third argument is a scalar reference which you may use to get the current exit code, or set a new one.</dd> 
<dt>return if $orig_code == 42</dt> 
<dd>This is a short-cut to do nothing if the original exit code was already 42.</dd> 
<dt>$$new_exit_code_ref = 42</dt> 
<dd>This changes the exit code to 42.</dd>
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
