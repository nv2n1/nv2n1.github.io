---
title: "Test2::Tools(3)"
name: "test2-tools"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools/"
description: "Test2::Tools – Documentation for Tools."
---

<p>Test2::Tools – Documentation for Tools.</p> <h2>DESCRIPTION</h2>
<p>Tools are packages that export test functions, typically all related to a specific aspect of testing. If you have a couple different categories of exports then you may want to break them into separate modules.</p>
<p>Tools should export testing functions. Loading tools <b>should not</b> have side- effects, or alter the behavior of other tools. If you want to alter behaviors or create side-effects then you probably want to write a Test2::Plugin.</p> <h2>FAQ</h2>
<dl> 
<dt>Why is it called Test2::Tools, and not Test2::Tool?</dt> 
<dd>This question arises since Tools is the only namespace in the plural. This is because each Plugin should be a distinct unit of functionality, but a Tools dist can (and usually should) export several tools. A bundle is also typically described as a single unit. Nobody would like Test2::Bundles::Foo.</dd> 
<dt>Should my tools subclass Test2::Tools?</dt> 
<dd>No. Currently this class is empty. Eventually we may want to add behavior, in which case we do not want anyone to already be subclassing it.</dd>
</dl> <h2>HOW DO I WRITE A 'TOOLS' MODULE?</h2>
<p>It is very easy to write tools:</p>

<pre>    package Test2::Tools::Mine
    use strict;
    use warnings;
    # All tools should use the context() function.
    use Test2::API qw/context/;
    our @EXPORTS = qw/ok plan/;
    use base 'Exporter';
    sub ok($;$) {
        my ($bool, $name) = @_;
        # All tool functions should start by grabbing a context
        my $ctx = context();
        # The context is the primary interface for generating events
        $ctx-&gt;ok($bool, $name);
        # When you are done you release the context
        $ctx-&gt;release;
        return $bool ? 1 : 0;
    }
    sub plan {
        my ($max) = @_;
        my $ctx = context();
        $ctx-&gt;plan($max);
        $ctx-&gt;release;
    }
    1;
</pre>
<p>See Test2::API::Context for documentation on what the $ctx object can do.</p> <h2>SOURCE</h2>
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
