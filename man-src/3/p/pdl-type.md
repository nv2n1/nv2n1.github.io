---
title: "PDL::Type(3)"
name: "pdl-type"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-type/"
description: "PDL::Type – Objects encapsulating datatypes for PDL transformations"
---

<p>PDL::Type – Objects encapsulating datatypes for PDL transformations</p> <h2>SYNOPSIS</h2>
<pre><code>  $p = pdl('1 2 3');
  print $p-&gt;type;
  # double</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates type information for PDL ndarrays. The type method of an ndarray returns a &quot;PDL::Type&quot; object. For further examples check again the type method.</p>
<p>Comparison and stringification are overloaded so that you can compare and print type objects, e.g.</p>

<pre>  $nofloat = 1 if $pdl-&gt;type &lt; float;
  die &quot;must be double&quot; if $type != double;
</pre>
<p>It has methods to access type information.</p> <h2>METHODS</h2> <h3>enum</h3>
<p>Returns the number representing this datatype (see get_datatype).</p> <h3>symbol</h3>
<p>Returns one of 'PDL_SB', 'PDL_B', 'PDL_S', 'PDL_US', 'PDL_L', 'PDL_UL', 'PDL_IND', 'PDL_ULL', 'PDL_LL', 'PDL_F', 'PDL_D', 'PDL_LD', 'PDL_CF', 'PDL_CD', or 'PDL_CLD'.</p> <h3>ctype</h3>
<p>Returns the macro used to represent this type in C code (eg 'PDL_Long').</p> <h3>convertfunc</h3>
<p>Lower-case version of the &quot;shortctype&quot;.</p> <h3>ppsym</h3>
<p>The letter used to represent this type in PP code (eg 'U' for ushort).</p> <h3>realctype</h3>
<p>The actual C type used to store this type.</p> <h3>shortctype</h3>
<p>The value returned by &quot;ctype&quot; without the 'PDL_' prefix.</p> <h3>badvalue</h3>
<p>The special numerical value used to represent bad values for this type. See &quot;badvalue&quot; in PDL::Bad for more details.</p> <h3>isnan</h3>
<p>Given a string representing a C value, will return a C expression for this type that indicates whether that value is NaN (for complex values, if <i>either</i> is NaN).</p> <h3>isfinite</h3>
<p>Given a string representing a C value, will return a C expression for this type that indicates whether that value is finite (for complex values, if <i>both</i> are finite).</p> <h3>floatsuffix</h3>
<p>The string appended to floating-point functions for this floating-point type. Returns &quot;INVALID&quot; if called on non-floating-point type.</p> <h3>orig_badvalue</h3>
<p>The default special numerical value used to represent bad values for this type. (You can change the value that represents bad values for each type during runtime.) See the orig_badvalue routine in PDL::Bad for more details.</p> <h3>bswap</h3>
<p>Returns the appropriate &quot;bswap*&quot; from PDL::IO::Misc for the size of this type, including a no-op for types of size 1. Note this means a one-line construction means you must call the return value:</p>

<pre>  $pdl-&gt;type-&gt;bswap-&gt;($pdl);
</pre> <h3>real</h3>
<p>Returns whether the type is real-only (true) or can hold complex values (false).</p>

<pre>  die &quot;Real data only!&quot; if !$pdl-&gt;type-&gt;real;
</pre> <h3>unsigned</h3>
<p>Returns whether the type can hold signed values (false) or not (true).</p> <h3>integer</h3>
<p>Returns whether the type can hold non-integer, a.k.a. floating-point, values (false) or not (true).</p>
