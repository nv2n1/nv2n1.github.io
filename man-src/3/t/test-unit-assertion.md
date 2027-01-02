---
title: "Test::Unit::Assertion(3)"
name: "test-unit-assertion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-assertion/"
description: "Any assertion class that expects to plug into Test::Unit::Assert needs to implement this interface."
---

<p>Test::Unit::Assertion – The abstract base class for assertions</p> <h2>NAME</h2>
<p>Any assertion class that expects to plug into Test::Unit::Assert needs to implement this interface.</p> <h3>Required methods</h3>
<dl> 
<dt>new</dt> 
<dd>Creates a new assertion object. Takes whatever arguments you desire. Isn't strictly necessary for the framework to work with this class but is generally considered a good idea.</dd> 
<dt>do_assertion</dt> 
<dd>This is the important one. If Test::Unit::Assert::assert is called with an object as its first argument then it does:  <pre>    $_[0]-&gt;do_assertion(@_[1 .. $#_]) ||
        $self-&gt;fail(&quot;Assertion failed&quot;);
    </pre> <p>This means that &quot;do_assertion&quot; should return true if the assertion succeeds and false if it doesn't. Or, you can fail by throwing a Test::Unit::Failure object, which will get caught further up the stack and used to produce a sensible error report. Generally it's good practice for do_assertion to die with a meaningful error on assertion failure rather than just returning false.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2001 Piers Cawley &lt;pdcawley@iterative-software.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Assert</li> <li>Test::Unit::CodeRef</li> <li>Test::Unit::Regexp</li>
</ul>
