---
title: "Mock::Quick::Object(3)"
name: "mock-quick-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-quick-object/"
description: "Mock::Quick::Object – Object mocking for Mock::Quick"
---

<p>Mock::Quick::Object – Object mocking for Mock::Quick</p> <h2>DESCRIPTION</h2>
<p>Provides object mocking. See Mock::Quick for a better interface.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mock::Quick::Object;
    use Mock::Quick::Method;
    my $obj = Mock::Quick::Object-&gt;new(
        foo =&gt; 'bar',            # define attribute
        do_it =&gt; qmeth { ... },  # define method
        ...
    );
    is( $obj-&gt;foo, 'bar' );
    $obj-&gt;foo( 'baz' );
    is( $obj-&gt;foo, 'baz' );
    $obj-&gt;do_it();
    # define the new attribute automatically
    $obj-&gt;bar( 'xxx' );
    # define a new method on the fly
    $obj-&gt;baz( Mock::Quick::Method-&gt;new( sub { ... });
    # remove an attribute or method
    $obj-&gt;baz( \$Mock::Quick::Util::CLEAR );</code></pre><h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Chad Granum</p>
<p>Mock-Quick is free software; Standard perl licence.</p>
<p>Mock-Quick is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
