---
title: "Test::Unit::Assertion::Exception(3)"
name: "test-unit-assertion-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-assertion-exception/"
description: "Test::Unit::Assertion::Exception – A assertion for raised exceptions"
---

<p>Test::Unit::Assertion::Exception – A assertion for raised exceptions</p> <h2>SYNOPSIS</h2>
<pre><code>    require Test::Unit::Assertion::Exception;
    my $assert_raised =
      Test::Unit::Assertion::Exception-&gt;new('MyException');
    # This should succeed
    $assert_eq-&gt;do_assertion(sub { MyException-&gt;throw() });
    # This should fail
    $assert_eq-&gt;do_assertion(sub { });</code></pre><h2>DESCRIPTION</h2>
<p>Although the SYNOPSIS shows how you'd use Test::Unit::Assertion::Exception directly, it is more sensibly used indirectly via Test::Unit::Test::assert_raises(), which instantiates a &quot;Test::Unit::Assertion::Exception&quot;.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001 Piers Cawley &lt;pdcawley@iterative-software.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestCase</li> <li>Test::Unit::Assertion</li>
</ul>
