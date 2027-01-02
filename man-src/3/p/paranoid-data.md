---
title: "Paranoid::Data(3)"
name: "paranoid-data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-data/"
description: "Paranoid::Data – Misc. Data Manipulation Functions"
---

<p>Paranoid::Data – Misc. Data Manipulation Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Data.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $rv = deepCopy($source, $target);
    $rv = deepCopy(@source, @target);
    $rv = deepCopy(%source, %target);
    $rv = deepCmp($source, $target);
    $rv = deepCmp(@source, @target);
    $rv = deepCmp(%source, %target);
    $rv = has64bInt();
    ($low, $high) = quad2Longs($quad);
    $quad         = longs2Quad($low, $high);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides data manipulation functions.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    deepCopy deepCmp has64bInt
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>deepCopy</h3>
<pre>    $rv = deepCopy($source, $target);
    $rv = deepCopy(@source, @target);
    $rv = deepCopy(%source, %target);
</pre>
<p>This function performs a deep and safe copy of arbitrary data structures, checking for circular references along the way. Hashes and lists are safely duplicated while all other data types are just copied. This means that any embedded object references, etc., are identical in both the source and the target, which is probably not what you want.</p>
<p>In short, this should only be used on pure hash/list/scalar value data structures. Both the source and the target data types must be of an identical type.</p>
<p>This function returns the number of elements copied unless it runs into a problem (such as a circular reference), in which case it returns a zero.</p> <h3>deepCmp</h3>
<pre>    $rv = deepCmp($source, $target);
    $rv = deepCmp(@source, @target);
    $rv = deepCmp(%source, %target);
</pre>
<p>This function performs a deep comparison of arbitrarily complex data structures (i.e., hashes of lists of lists of scalars, etc.). It returns true if the values of the structures are identical, false otherwise. Like the <b>deepCopy</b> function there are no provisions for evaluating objects beyond what their values are when coerced as scalar types.</p>
<p>End sum, the same caveats that applied to <b>deepCopy</b> apply here.</p> <h3>has64bInt</h3>
<pre>    $rv = has64bInt();
</pre>
<p>This function returns a boolean value denoting whether the platform has native 64bit integers or not.</p> <h3>quad2Longs</h3>
<pre>    ($low, $high) = quad2Longs($quad);
</pre>
<p>This function takes any 64bit integer and splits it into two native longs, in the order of low order long, high order long. This function will still work on platforms that don't support native quads. In that case, it will just be assumed that the high order bytes equal zero.</p> <h3>longs2Quad</h3>
<pre>    $quad = longs2Quad($low, $high);
</pre>
<p>This function takes two longs and combines them into a single native quad. This function will still work on platforms without native quad support, but only if the value of the quad is small enough to fit into a long, which is what's actually returned in that scenario.</p>
<p>In the case of the high order bytes are not zero on a platform without native quad support, this function will return undef.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
