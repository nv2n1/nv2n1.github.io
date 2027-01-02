---
title: "curry(3)"
name: "curry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curry/"
description: "curry – Create automatic curried method call closures for any class or object"
---

<p>curry – Create automatic curried method call closures for any class or object</p> <h2>SYNOPSIS</h2>
<pre><code>  use curry;
  my $code = $obj-&gt;curry::frobnicate('foo');</code></pre><p>is equivalent to:</p><pre><code>  my $code = sub { $obj-&gt;frobnicate(foo =&gt; @_) };</code></pre><p>If you have a method name (or a coderef), you can call (as of version 2):</p><pre><code>  my $code = $obj-&gt;curry::_($method =&gt; 'foo');</code></pre><p>Additionally,</p><pre><code>  use curry::weak;
  my $code = $obj-&gt;curry::weak::frobnicate('foo');</code></pre><p>is equivalent to:</p><pre><code>  my $code = do {
    Scalar::Util::weaken(my $weak_obj = $obj);
    sub {
      return unless $weak_obj; # in case it already went away
      $weak_obj-&gt;frobnicate(foo =&gt; @_)
    };
  };</code></pre><p>Similarly, given a method name or coderef (as of version 2):</p><pre><code>  my $code = $obj-&gt;curry::weak::_($method =&gt; 'foo');</code></pre><p>There are also $curry::curry and $curry::weak globals that work equivalently to "curry::_" and "curry::weak::_" respectively - you'll quite possibly see them in existing code because they were provided in pre-2.0 versions but they're unlikely to be the best option for new code.</p><h2>RATIONALE</h2>
<p>How many times have you written</p>

<pre>  sub { $obj-&gt;something($some, $args, @_) }
</pre>
<p>or worse still needed to weaken it and had to check and re-check your code to be sure you weren't closing over things the wrong way?</p>
<p>Right. That's why I wrote this.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>None yet - maybe this software is perfect! (ahahahahahahahahaha)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 the curry &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
