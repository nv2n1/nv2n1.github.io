---
title: "Set::Infinite::_recurrence(3)"
name: "set-infinite-_recurrence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-infinite-_recurrence/"
description: "Set::Infinite::_recurrence – Extends Set::Infinite with recurrence functions"
---

<p>Set::Infinite::_recurrence – Extends Set::Infinite with recurrence functions</p> <h2>SYNOPSIS</h2>
<pre><code>    $recurrence = $base_set-&gt;_recurrence ( \&amp;next, \&amp;previous );</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal class used by the DateTime::Set module. The API is subject to change.</p>
<p>It provides all functionality provided by Set::Infinite, plus the ability to define recurrences with arbitrary objects, such as dates.</p> <h2>METHODS</h2>
<ul> <li>_recurrence ( \&amp;next, \&amp;previous ) <p>Creates a recurrence set. The set is defined inside a 'base set'.</p>  <pre>   $recurrence = $base_set-&gt;_recurrence ( \&amp;next, \&amp;previous );
    </pre> <p>The recurrence functions take one argument, and return the 'next' or the 'previous' occurrence.</p> <p>Example: defines the set of all 'integer numbers':</p>  <pre>    use strict;
    use Set::Infinite::_recurrence;
    use POSIX qw(floor);
    # define the recurrence span
    my $forever = Set::Infinite::_recurrence-&gt;new( 
        Set::Infinite::_recurrence::NEG_INFINITY, 
        Set::Infinite::_recurrence::INFINITY
    );
    my $recurrence = $forever-&gt;_recurrence(
        sub {   # next
                floor( $_[0] + 1 ) 
            },   
        sub {   # previous
                my $tmp = floor( $_[0] ); 
                $tmp &lt; $_[0] ? $tmp : $_[0] - 1
            },   
    );
    print &quot;sample recurrence &quot;,
          $recurrence-&gt;intersection( -5, 5 ), &quot;\n&quot;;
    # sample recurrence -5,-4,-3,-2,-1,0,1,2,3,4,5
    {
        my $x = 234.567;
        print &quot;next occurrence after $x = &quot;,
              $recurrence-&gt;{param}[0]-&gt;( $x ), &quot;\n&quot;;  # 235
        print &quot;previous occurrence before $x = &quot;,
              $recurrence-&gt;{param}[2]-&gt;( $x ), &quot;\n&quot;;  # 234
    }
    {
        my $x = 234;
        print &quot;next occurrence after $x = &quot;,
              $recurrence-&gt;{param}[0]-&gt;( $x ), &quot;\n&quot;;  # 235
        print &quot;previous occurrence before $x = &quot;,
              $recurrence-&gt;{param}[2]-&gt;( $x ), &quot;\n&quot;;  # 233
    }
    </pre> </li> <li>is_forever <p>Returns true if the set is a single span, ranging from -Infinity to Infinity.</p> </li> <li>_is_recurrence <p>Returns true if the set is an unbounded recurrence, ranging from -Infinity to Infinity.</p> </li>
</ul> <h2>CONSTANTS</h2>
<ul> <li>INFINITY <p>The &quot;Infinity&quot; value.</p> </li> <li>NEG_INFINITY <p>The &quot;-Infinity&quot; value.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Support is offered through the &quot;datetime@perl.org&quot; mailing list.</p>
<p>Please report bugs using rt.cpan.org</p> <h2>AUTHOR</h2>
<p>Flavio Soibelmann Glock &lt;fglock@gmail.com&gt;</p>
<p>The recurrence generation algorithm is based on an idea from Dave Rolsky.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can distribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Set::Infinite</p>
<p>DateTime::Set</p>
<p>For details on the Perl DateTime Suite project please see &lt;http://datetime.perl.org&gt;.</p>
