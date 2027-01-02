---
title: "Scalar::Defer(3)"
name: "scalar-defer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalar-defer/"
description: "Scalar::Defer – Lazy evaluation in Perl"
---

<p>Scalar::Defer – Lazy evaluation in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Scalar::Defer; # exports 'defer', 'lazy' and 'force'
    my ($x, $y);
    my $dv = defer { ++$x };    # a deferred value (not memoized)
    my $lv = lazy { ++$y };     # a lazy value (memoized)
    print "$dv $dv $dv"; # 1 2 3
    print "$lv $lv $lv"; # 1 1 1
    my $forced = force $dv;     # force a normal value out of $dv
    print "$forced $forced $forced"; # 4 4 4</code></pre><h2>DESCRIPTION</h2>
<p>This module exports two functions, &quot;defer&quot; and &quot;lazy&quot;, for constructing values that are evaluated on demand. It also exports a &quot;force&quot; function to force evaluation of a deferred value.</p> <h3>defer {...}</h3>
<p>Takes a block or a code reference, and returns a deferred value. Each time that value is demanded, the block is evaluated again to yield a fresh result.</p> <h3>lazy {...}</h3>
<p>Like &quot;defer&quot;, except the value is computed at most once. Subsequent evaluation will simply use the cached result.</p> <h3>force $value</h3>
<p>Force evaluation of a deferred value to return a normal value. If $value was already a normal value, then &quot;force&quot; simply returns it.</p> <h3>is_deferred $value</h3>
<p>Tells whether the argument is a deferred value or not. (Lazy values are deferred too.)</p>
<p>The &quot;is_deferred&quot; function is not exported by default; to import it, name it explicitly in the import list.</p> <h2>NOTES</h2>
<p>Deferred values are not considered objects (&quot;ref&quot; on them returns 0), although you can still call methods on them, in which case the invocant is always the forced value.</p>
<p>Unlike the &quot;tie&quot;-based Data::Lazy, this module operates on <i>values</i>, not <i>variables</i>. Therefore, assigning another value into $dv and $lv above will simply replace the value, instead of triggering a &quot;STORE&quot; method call.</p>
<p>Similarly, assigning $dv or $dv into another variable will not trigger a &quot;FETCH&quot; method, but simply propagates the deferred value over without evaluationg. This makes it much faster than a &quot;tie&quot;-based implementation -- even under the worst case scenario, where it's always immediately forced after creation, this module is still twice as fast than Data::Lazy.</p> <h2>CAVEATS</h2>
<p>Bad things may happen if this module interacts with any other code which fiddles with package 0.</p>
<p>Performance of creating new deferred or lazy values can be quite poor under perl 5.8.9. This is due a bugfix since 5.8.8, where re-blessing an overloaded object caused bad interactions with other references to the same value. 5.8.9's solution involves walking the arenas to find all other references to the same object, which can cause &quot;bless&quot; (and thus &quot;defer&quot; in Scalar::Defer to be up to three orders of magnitude slower than usual. perl 5.10.0 and higher do not suffer from this problem.</p> <h2>SEE ALSO</h2>
<p>Data::Thunk, which implements &quot;lazy&quot; values that can replace itself upon forcing, leaving a minimal trace of the thunk, with some sneaky XS magic in Data::Swap.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006, 2007, 2008, 2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
