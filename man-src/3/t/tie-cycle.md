---
title: "Tie::Cycle(3)"
name: "tie-cycle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-cycle/"
description: "Tie::Cycle – Cycle through a list of values via a scalar."
---

<p>Tie::Cycle – Cycle through a list of values via a scalar.</p> <h2>SYNOPSIS</h2>
<pre><code>        use v5.10;
        use Tie::Cycle;
        tie my $cycle, 'Tie::Cycle', [ qw( FFFFFF 000000 FFFF00 ) ];
        say $cycle; # FFFFFF
        say $cycle; # 000000
        say $cycle; # FFFF00
        say $cycle; # FFFFFF  back to the beginning
        (tied $cycle)-&gt;reset;  # back to the beginning</code></pre><h2>DESCRIPTION</h2>
<p>You use &quot;Tie::Cycle&quot; to go through a list over and over again. Once you get to the end of the list, you go back to the beginning. You don't have to worry about any of this since the magic of tie does that for you.</p>
<p>The tie takes an array reference as its third argument. The tie should succeed unless the argument is not an array reference. Previous versions required you to use an array that had more than one element (what's the pointing of looping otherwise?), but I've removed that restriction since the number of elements you want to use may change depending on the situation.</p>
<p>During the tie, this module makes a shallow copy of the array reference. If the array reference contains references, and those references are changed after the tie, the elements of the cycle will change as well. See the included <i>test.pl</i> script for an example of this effect.</p> <h2>OBJECT METHODS</h2>
<p>You can call methods on the underlying object (which you access with tied() ).</p>
<dl> 
<dt>reset</dt> 
<dd>Roll the iterator back to the starting position. The next access will give the first element in the list.</dd> 
<dt>previous</dt> 
<dd>Give the previous element. This does not affect the current position.</dd> 
<dt>next</dt> 
<dd>Give the next element. This does not affect the current position. You can peek at the next element if you like.</dd>
</dl> <h2>SOURCE AVAILABILITY</h2>
<p>This module is on Github:</p>

<pre>        https://github.com/briandfoy/tie-cycle
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2000-2026, brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;. All rights reserved. This software is available under the Artistic License 2.0.</p>
