---
title: "Test2::Tools::Class(3)"
name: "test2-tools-class"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-class/"
description: "Test2::Tools::Class – Test2 implementation of the tools for testing classes."
---

<p>Test2::Tools::Class – Test2 implementation of the tools for testing classes.</p> <h2>DESCRIPTION</h2>
<p>Test2 based tools for validating classes and objects. These are similar to some tools from Test::More, but they have a more consistent interface.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Class;
    isa_ok($CLASS_OR_INSTANCE, $PARENT_CLASS1, $PARENT_CLASS2, ...);
    isa_ok($CLASS_OR_INSTANCE, [$PARENT_CLASS1, $PARENT_CLASS2, ...], "Test Name");
    can_ok($CLASS_OR_INSTANCE, $METHOD1, $METHOD2, ...);
    can_ok($CLASS_OR_INSTANCE, [$METHOD1, $METHOD2, ...], "Test Name");
    DOES_ok($CLASS_OR_INSTANCE, $ROLE1, $ROLE2, ...);
    DOES_ok($CLASS_OR_INSTANCE, [$ROLE1, $ROLE2, ...], "Test Name");</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>can_ok($thing, @methods)</dt> 
 
<dt>can_ok($thing, \@methods, $test_name)</dt> 
<dd>This checks that $thing (either a class name, or a blessed instance) has the specified methods. <p>If the second argument is an arrayref then it will be used as the list of methods leaving the third argument to be the test name.</p> </dd> 
<dt>isa_ok($thing, @classes)</dt> 
 
<dt>isa_ok($thing, \@classes, $test_name)</dt> 
<dd>This checks that $thing (either a class name, or a blessed instance) is or subclasses the specified classes. <p>If the second argument is an arrayref then it will be used as the list of classes leaving the third argument to be the test name.</p> </dd> 
<dt>DOES_ok($thing, @roles)</dt> 
 
<dt>DOES_ok($thing, \@roles, $test_name)</dt> 
<dd>This checks that $thing (either a class name, or a blessed instance) does the specified roles. <p>If the second argument is an arrayref then it will be used as the list of roles leaving the third argument to be the test name.</p> <p><b>Note 1:</b> This uses the &quot;$class-&gt;DOES(...)&quot; method, not the does() method Moose provides.</p> <p><b>Note 2:</b> Not all perls have the DOES() method, if you use this on those perls the test will be skipped.</p> </dd>
</dl> <h2>SOURCE</h2>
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
