---
title: "Test::Unit::Assertion::Regexp(3)"
name: "test-unit-assertion-regexp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-assertion-regexp/"
description: "Test::Unit::Assertion::Regexp – Assertion with regex matching"
---

<p>Test::Unit::Assertion::Regexp – Assertion with regex matching</p> <h2>SYNOPSIS</h2>
<pre><code>    require Test::Unit::Assertion::Regexp;
    my $assert_re =
      Test::Unit::Assertion::Regexp-&gt;new(qr/a_pattern/);
    $assert_re-&gt;do_assertion('a_string');</code></pre><p>This is rather more detail than the average user will need. Test::Unit::Assertion::Regexp objects are generated automagically by Test::Unit::Assert::assert when it is passed a regular expression as its first parameter.</p><pre><code>    sub test_foo {
      ...
      $self-&gt;assert(qr/some_pattern/, $result);
    }</code></pre><p>If the assertion fails then the object throws an exception with details of the pattern and the string it failed to match against.</p><p>Note that if you need to do a 'string does not match this pattern' type of assertion then you can do:</p><pre><code>   $self-&gt;assert(qr/(?!some_pattern)/, $some_string)</code></pre><p>ie. Make use of the negative lookahead assertion.</p><h2>IMPLEMENTS</h2>
<p>Test::Unit::Assertion::Regexp implements the Test::Unit::Assertion interface, which means it can be plugged into the Test::Unit::TestCase and friends' &quot;assert&quot; method with no ill effects.</p> <h2>DESCRIPTION</h2>
<p>The class is used by the framework to provide sensible 'automatic' reports when a match fails. The old:</p>

<pre>    $self-&gt;assert(scalar($foo =~ /pattern/), &quot;$foo didn't match /.../&quot;);
</pre>
<p>seems rather clumsy compared to this. If the regexp assertion fails, then the user is given a sensible error message, with the pattern and the string that failed to match it...</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001 Piers Cawley &lt;pdcawley@iterative-software.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestCase</li> <li>Test::Unit::Assertion</li>
</ul>
