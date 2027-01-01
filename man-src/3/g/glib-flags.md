---
title: "Glib::Flags(3)"
name: "glib-flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-flags/"
description: "Glib::Flags – methods and overloaded operators for flags"
---

<p>Glib::Flags – methods and overloaded operators for flags</p> <h2>HIERARCHY</h2>
<pre>  Glib::Flags
</pre> <h2>DESCRIPTION</h2>
<p>Glib maps flag and enum values to the nicknames strings provided by the underlying C libraries. Representing flags this way in Perl is an interesting problem, which Glib solves by using some cool overloaded operators.</p>
<p>The functions described here actually do the work of those overloaded operators. See the description of the flags operators in the &quot;This Is Now That&quot; section of Glib for more info.</p> <h2>METHODS</h2> <h3>scalar = $class-&gt;<b>new</b> ($a)</h3>
<dl> 
<dt>•</dt> 
<dd>$a (scalar)</dd>
</dl>
<p>Create a new flags object with given bits. This is for use from a subclass, it's not possible to create a &quot;Glib::Flags&quot; object as such. For example,</p>

<pre>    my $f1 = Glib::ParamFlags-&gt;new ('readable');
    my $f2 = Glib::ParamFlags-&gt;new (['readable','writable']);
</pre>
<p>An object like this can then be used with the overloaded operators.</p> <h3>scalar = $a-&gt;<b>all</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (scalar)</li>
</ul> <h3>aref = $f-&gt;<b>as_arrayref</b></h3>
<p>Return the bits of $f as a reference to an array of strings, like ['flagbit1','flagbit2']. This is the overload function for &quot;@{}&quot;, ie. arrayizing $f. You can call it directly as a method too.</p>
<p>Note that @$f gives the bits as a list, but as_arrayref gives an arrayref. If an arrayref is what you want then the method style <b>somefunc()</b>-&gt;as_arrayref can be more readable than [@{<b>somefunc()</b>}].</p> <h3>bool = $f-&gt;<b>bool</b></h3>
<p>Return 1 if any bits are set in $f, or 0 if none are set. This is the overload for $f in boolean context (like &quot;if&quot;, etc). You can call it as a method to get a true/false directly too.</p> <h3>integer = $a-&gt;<b>eq</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (integer)</li>
</ul> <h3>integer = $a-&gt;<b>ge</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (integer)</li>
</ul> <h3>scalar = $a-&gt;<b>intersect</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (scalar)</li>
</ul> <h3>integer = $a-&gt;<b>ne</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (integer)</li>
</ul> <h3>scalar = $a-&gt;<b>sub</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (scalar)</li>
</ul> <h3>scalar = $a-&gt;<b>union</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (scalar)</li>
</ul> <h3>scalar = $a-&gt;<b>xor</b> ($b, $swap)</h3>
<ul> <li>$b (scalar)</li> <li>$swap (scalar)</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
