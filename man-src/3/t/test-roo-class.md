---
title: "Test::Roo::Class(3)"
name: "test-roo-class"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-roo-class/"
description: "Test::Roo::Class – Base class for Test::Roo test classes"
---

<p>Test::Roo::Class – Base class for Test::Roo test classes</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>DESCRIPTION</h2>
<p>This module is the base class for Test::Roo test classes. It provides methods to run tests and anchor modifiers. Generally, you should not extend this class yourself, but use Test::Roo to do so instead.</p> <h2>ATTRIBUTES</h2> <h3>description</h3>
<p>A description for a subtest block wrapping all tests by the object. It is a 'lazy' attribute. Test classes may implement their own &quot;_build_description&quot; method to create a description from object attributes. Otherwise, the default is &quot;testing with CLASS&quot;.</p> <h2>METHODS</h2> <h3>run_tests</h3>
<pre>    # as a class method
    $class-&gt;run_tests();
    $class-&gt;run_tests($description);
    $class-&gt;run_tests($init_args);
    $class-&gt;run_tests($description $init_args);
    # as an object method
    $self-&gt;run_tests();
    $self-&gt;run_tests($description);
</pre>
<p>If called as a class method, this creates a test object using an optional hash reference of initialization arguments.</p>
<p>When called as an object method, or after an object has been generated, this method sets an optional description and runs tests. It will call the &quot;setup&quot; method (triggering any method modifiers), will run all tests (triggering any method modifiers on &quot;each_test&quot;) and will call the &quot;teardown&quot; method (triggering any method modifiers).</p>
<p>If a description is provided, it will override any initialized or generated &quot;description&quot; attribute.</p>
<p>The setup, tests and teardown will be executed in a Test::More subtest block.</p> <h3>setup</h3>
<p>This is an empty method used to anchor method modifiers. It should not be overridden by subclasses.</p> <h3>each_test</h3>
<p>This method wraps the code references set by the &quot;test&quot; function from Test::Roo or Test::Roo::Role in a Test::More subtest block.</p>
<p>It may also be used to anchor modifiers that should run before or after each test block, though this can lead to brittle design as modifiers will globally affect every test block, including composed ones.</p> <h3>teardown</h3>
<p>This is an empty method used to anchor method modifiers. It should not be overridden by subclasses.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
