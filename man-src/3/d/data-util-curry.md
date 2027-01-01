---
title: "Data::Util::Curry(3)"
name: "data-util-curry"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-util-curry/"
description: "Data::Util::Curry – Curries functions and methods"
---

<p>Data::Util::Curry – Curries functions and methods</p> <h2>SYNOPSIS</h2>
<pre><code>        use feature 'say';
        use Data::Util qw(curry);
        sub sum{
                my $total = 0;
                for my $x(@_){
                        $total += $x;
                }
                return $total;
        }
        # placeholder "\0" indicates a subscript of the arguments
        say curry(\&amp;add, \0, 42)-&gt;(10); # 52
        # placeholder "*_" indicates all the arguments
        say curry(\&amp;add, *_)-&gt;(1 .. 10); # 55
        # two subscripts and the rest of the arguments
        say curry(\&amp;add, *_, \1, \0)-&gt;(1 .. 5); # 3 + 4 + 5 + 1 + 2</code></pre><h2>DESCRIPTION</h2>
<p>(todo)</p> <h2>EXAMPLES</h2> <h3>Currying Functions</h3>
<pre>        curry(\&amp;f, \0, 2)-&gt;(1); # f(1, 2)
        curry(\&amp;f, 3, \0)-&gt;(4); # f(3, 4)
        curry(\&amp;f, *_)-&gt;(5, 6); # f(5, 6)
        curry(\&amp;f, \0, \1, *_)-&gt;(1, 2, 3, 4); # f(1, 2, 3, 4)
        curry(\&amp;f, *_, \0, \1)-&gt;(1, 2, 3, 4); # f(3, 4, 1, 2)
</pre> <h3>Currying Methods</h3>
<pre>        curry($obj, 'something', *_)-&gt;(1, 2);  # $obj-&gt;something(1, 2)
        curry($obj, 'something',
                foo =&gt; \0,
                bar =&gt; \1)-&gt;(1, 2); # $obj-&gt;something(foo =&gt; 1, bar =&gt; 2)
        curry(\0, 'something', \1)-&gt;($obj, 42);   # $obj-&gt;something(42)
        curry($obj, \0, *_)-&gt;('something', 1, 2); # $obj-&gt;something(1, 2)
</pre> <h3>Argument Semantics</h3>
<pre>        sub incr{ $_[0]++ }
        my $i = 0;
        curry(\&amp;incr, \0)-&gt;($i); # $i++
        curry(\&amp;incr, *_)-&gt;($i); # $i++
        curry(\&amp;incr, $i)-&gt;();   # $i++
</pre> <h2>SEE ALSO</h2>
<p>Data::Util.</p>
