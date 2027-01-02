---
title: "Test::Unit::Assertion::CodeRef(3)"
name: "test-unit-assertion-coderef"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-assertion-coderef/"
description: "Test::Unit::Assertion::CodeRef – A delayed evaluation assertion using a Coderef"
---

<p>Test::Unit::Assertion::CodeRef – A delayed evaluation assertion using a Coderef</p> <h2>SYNOPSIS</h2>
<pre><code>    require Test::Unit::Assertion::CodeRef;
    my $assert_eq =
      Test::Unit::Assertion::CodeRef-&gt;new(sub {
        $_[0] eq $_[1]
          or Test::Unit::Failure-&gt;throw(-text =&gt;
                                          "Expected '$_[0]', got '$_[1]'\n");
      });
    $assert_eq-&gt;do_assertion('foo', 'bar');</code></pre><p>Although this is how you'd use Test::Unit::Assertion::CodeRef directly, it is more usually used indirectly via Test::Unit::Test::assert, which instantiates a Test::Unit::Assertion::CodeRef when passed a Coderef as its first argument.</p><h2>IMPLEMENTS</h2>
<p>Test::Unit::Assertion::CodeRef implements the Test::Unit::Assertion interface, which means it can be plugged into the Test::Unit::TestCase and friends' &quot;assert&quot; method with no ill effects.</p> <h2>DESCRIPTION</h2>
<p>This class is used by the framework to allow us to do assertions in a 'functional' manner. It is typically used generated automagically in code like:</p>

<pre>    $self-&gt;assert(sub {
                    $_[0] == $_[1]
                      or $self-&gt;fail(&quot;Expected $_[0], got $_[1]&quot;);
                  }, 1, 2);
</pre>
<p>(Note that if Damian Conway's Perl6 RFC for currying ever comes to pass then we'll be able to do this as:</p>

<pre>    $self-&gt;assert(^1 == ^2 || $self-&gt;fail(&quot;Expected ^1, got ^2&quot;), 1, 2)
</pre>
<p>which will be nice...)</p>
<p>If you have a working B::Deparse installed with your perl installation then, if an assertion fails, you'll see a listing of the decompiled coderef (which will be sadly devoid of comments, but should still be useful)</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001 Piers Cawley &lt;pdcawley@iterative-software.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::TestCase</li> <li>Test::Unit::Assertion</li>
</ul>
