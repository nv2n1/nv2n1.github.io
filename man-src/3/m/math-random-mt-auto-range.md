---
title: "Math::Random::MT::Auto::Range(3)"
name: "math-random-mt-auto-range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-mt-auto-range/"
description: "Math::Random::MT::Auto::Range – Range-valued PRNGs"
---

<p>Math::Random::MT::Auto::Range – Range-valued PRNGs</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Math::Random::MT::Auto::Range;
    # Integer random number range
    my $die = Math::Random::MT::Auto::Range-&gt;new(LO =&gt; 1, HI =&gt; 6);
    my $roll = $die-&gt;rrand();
    # Floating-point random number range
    my $compass = Math::Random::MT::Auto::Range-&gt;new(LO =&gt; 0, HI =&gt; 360,
                                                     TYPE =&gt; 'DOUBLE');
    my $course = $compass-&gt;rrand();</code></pre><h2>DESCRIPTION</h2>
<p>This module creates range-valued pseudorandom number generators (PRNGs) that return random values between two specified limits.</p>
<p>While useful in itself, the primary purpose of this module is to provide an example of how to create subclasses of Math::Random::MT::Auto within Object::InsideOut's inside-out object model.</p> <h2>MODULE DECLARATION</h2>
<p>Add the following to the top of our application code:</p>

<pre>    use strict;
    use warnings;
    use Math::Random::MT::Auto::Range;
</pre>
<p>This module is strictly OO, and does not export any functions or symbols.</p> <h2>METHODS</h2>
<dl> 
<dt>Math::Random::MT::Auto::Range-&gt;new</dt> 
<dd>Creates a new range-valued PRNG.  <pre>    my $prng = Math::Random::MT::Auto::Range-&gt;new( %options );
    </pre> <p>Available options are:</p> </dd>
</dl> <dl> 
<dt>'LOW' =&gt; $num</dt> 
 
<dt>'HIGH' =&gt; $num</dt> 
<dd>Sets the limits over which the values return by the PRNG will range. These arguments are mandatory, and &quot;LOW&quot; must not be equal to &quot;HIGH&quot;. <p>If the &quot;TYPE&quot; for the PRNG is &quot;INTEGER&quot;, then the range will be &quot;LOW&quot; to &quot;HIGH&quot; inclusive (i.e., [LOW, HIGH]). If &quot;DOUBLE&quot;, then &quot;LOW&quot; inclusive to &quot;HIGH&quot; exclusive (i.e., [LOW, HIGH)).</p> <p>&quot;LO&quot; and &quot;HI&quot; can be used as synonyms for &quot;LOW&quot; and &quot;HIGH&quot;, respectively.</p> </dd> 
<dt>'TYPE' =&gt; 'INTEGER'</dt> 
 
<dt>'TYPE' =&gt; 'DOUBLE'</dt> 
<dd>Sets the type for the values returned from the PRNG. If &quot;TYPE&quot; is not specified, it will default to &quot;INTEGER&quot; if both &quot;LOW&quot; and &quot;HIGH&quot; are integers.</dd>
</dl> <p>The options above are also supported using lowercase and mixed-case (e.g., 'low', 'hi', 'Type', etc.).</p>
<p>Additionally, objects created with this package can take any of the options supported by the Math::Random::MT::Auto class, namely, &quot;STATE&quot;, &quot;SEED&quot; and &quot;STATE&quot;.</p> <dl> 
<dt>$obj-&gt;new</dt> 
<dd>Creates a new PRNG in the same manner as &quot;Math::Random::MT::Auto::Range-&gt;new&quot;.  <pre>    my $prng2 = $prng1-&gt;new( %options );
    </pre> </dd>
</dl>
<p>In addition to the methods describe below, the objects created by this package inherit all the object methods provided by the Math::Random::MT::Auto class, including the &quot;-&quot;<b>clone()</b>&gt; method.</p>
<dl> 
<dt>$obj-&gt;rrand</dt> 
<dd>Returns a random number of the configured type within the configured range.  <pre>    my $rand = $prng-&gt;rrand();
    </pre> <p>If the &quot;TYPE&quot; for the PRNG is &quot;INTEGER&quot;, then the range will be &quot;LOW&quot; to &quot;HIGH&quot; inclusive (i.e., [LOW, HIGH]). If &quot;DOUBLE&quot;, then &quot;LOW&quot; inclusive to &quot;HIGH&quot; exclusive (i.e., [LOW, HIGH)).</p> </dd> 
<dt>$obj-&gt;set_range_type</dt> 
<dd>Sets the numeric type for the random numbers returned by the PRNG.  <pre>    $prng-&gt;set_range_type('INTEGER');
      # or
    $prng-&gt;set_range_type('DOUBLE');
    </pre> </dd> 
<dt>$obj-&gt;get_range_type</dt> 
<dd>Returns the numeric type ('INTEGER' or 'DOUBLE') for the random numbers returned by the PRNG.  <pre>    my $type = $prng-&gt;get_range_type();
    </pre> </dd> 
<dt>$obj-&gt;set_range</dt> 
<dd>Sets the limits for the PRNG's return value range.  <pre>    $prng-&gt;set_range($lo, $hi);
    </pre> <p>$lo must not be equal to $hi.</p> </dd> 
<dt>$obj-&gt;get_range</dt> 
<dd>Returns a list of the PRNG's range limits.  <pre>    my ($lo, $hi) = $prng-&gt;get_range();
    </pre> </dd>
</dl> <h2>INSIDE-OUT OBJECTS</h2>
<p>Capabilities provided by Object::InsideOut are supported by this modules. See &quot;INSIDE-OUT OBJECTS&quot; in Math::Random::MT::Auto for more information.</p> <h3>Coercion</h3>
<p>Object coercion is supported in the same manner as documented in See &quot;Coercion&quot; in Math::Random::MT::Auto except that the underlying random number method is &quot;-&gt;rrand()&quot;.</p> <h2>DIAGNOSTICS</h2>
<ul> <li>Missing parameter: LOW</li> <li>Missing parameter: HIGH <p>The LOW and HIGH values for the range must be specified to -&gt;<b>new()</b>.</p> </li> <li>Arg to -&gt;<b>set_range_type()</b> must be 'INTEGER' or 'DOUBLE' <p>Self explanatory.</p> </li> <li>-&gt;<b>range()</b> requires two numeric args <p>Self explanatory.</p> </li> <li>Invalid arguments: LOW and HIGH are equal <p>You cannot specify a range of zero width.</p> </li>
</ul>
<p>This module will reverse the range limits if they are specified in the wrong order (i.e., it makes sure that &quot;LOW &lt; HIGH&quot;).</p> <h2>SEE ALSO</h2>
<p>Math::Random::MT::Auto</p>
<p>Object::InsideOut</p> <h2>AUTHOR</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 - 2009 Jerry D. Hedden. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
