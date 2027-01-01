---
title: "Number::Compare(3)"
name: "number-compare"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-compare/"
description: "Number::Compare – numeric comparisons"
---

<p>Number::Compare – numeric comparisons</p> <h2>SYNOPSIS</h2>
<pre><code> Number::Compare-&gt;new("&gt;1Ki")-&gt;test(1025); # is 1025 &gt; 1024
 my $c = Number::Compare-&gt;new("&gt;1M");
 $c-&gt;(1_200_000);                          # slightly terser invocation</code></pre><h2>DESCRIPTION</h2>
<p>Number::Compare compiles a simple comparison to an anonymous subroutine, which you can call with a value to be tested again.</p>
<p>Now this would be very pointless, if Number::Compare didn't understand magnitudes.</p>
<p>The target value may use magnitudes of kilobytes (&quot;k&quot;, &quot;ki&quot;), megabytes (&quot;m&quot;, &quot;mi&quot;), or gigabytes (&quot;g&quot;, &quot;gi&quot;). Those suffixed with an &quot;i&quot; use the appropriate 2**n version in accordance with the IEC standard: http://physics.nist.gov/cuu/Units/binary.html</p> <h2>METHODS</h2> <h3>-&gt;new( $test )</h3>
<p>Returns a new object that compares the specified test.</p> <h3>-&gt;test( $value )</h3>
<p>A longhanded version of $compare-&gt;( $value ). Predates blessed subroutine reference implementation.</p> <h3>-&gt;parse_to_perl( $test )</h3>
<p>Returns a perl code fragment equivalent to the test.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002,2011 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>http://physics.nist.gov/cuu/Units/binary.html</p>
