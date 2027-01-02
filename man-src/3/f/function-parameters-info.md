---
title: "Function::Parameters::Info(3)"
name: "function-parameters-info"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-parameters-info/"
description: "Function::Parameters::Info – Information about parameter lists"
---

<p>Function::Parameters::Info – Information about parameter lists</p> <h2>SYNOPSIS</h2>
<pre><code>    use Function::Parameters;
    fun foo($x, $y, :$hello, :$world = undef) {}
    my $info = Function::Parameters::info \&amp;foo;
    my @p0 = $info-&gt;invocants;            # ()
    my @p1 = $info-&gt;positional_required;  # ('$x', '$y')
    my @p2 = $info-&gt;positional_optional;  # ()
    my @p3 = $info-&gt;named_required;       # ('$hello')
    my @p4 = $info-&gt;named_optional;       # ('$world')
    my $p5 = $info-&gt;slurpy;               # undef
    my $min = $info-&gt;args_min;  # 4
    my $max = $info-&gt;args_max;  # inf
    my @invocants = Function::Parameters::info(method () { 42 })-&gt;invocants;
    # ('$self')
    my $slurpy = Function::Parameters::info(fun (@) {})-&gt;slurpy;  # '@'</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Function::Parameters::info&quot; returns objects of this class to describe parameter lists of functions. See below for &quot;Parameter Objects&quot;. The following methods are available:</p>
<p><i>$info</i><i>-&gt;invocants</i></p>
<p>Returns a list of parameter objects for the variables into which initial arguments are &quot;shift&quot;ed automatically (or a count in scalar context). This will usually return &quot;()&quot; for normal functions and &quot;('$self')&quot; for methods.</p>
<p><i>$info</i><i>-&gt;positional_required</i></p>
<p>Returns a list of parameter objects for the required positional parameters (or a count in scalar context).</p>
<p><i>$info</i><i>-&gt;positional_optional</i></p>
<p>Returns a list of parameter objects for the optional positional parameters (or a count in scalar context).</p>
<p><i>$info</i><i>-&gt;named_required</i></p>
<p>Returns a list of parameter objects for the required named parameters (or a count in scalar context).</p>
<p><i>$info</i><i>-&gt;named_optional</i></p>
<p>Returns a list of parameter objects for the optional named parameters (or a count in scalar context).</p>
<p><i>$info</i><i>-&gt;slurpy</i></p>
<p>Returns a parameter object for the final array or hash that gobbles up all remaining arguments, or &quot;undef&quot; if no such thing exists.</p>
<p><i>$info</i><i>-&gt;args_min</i></p>
<p>Returns the minimum number of arguments this function requires. This is computed as follows: Invocants and required positional parameters count 1 each. Optional parameters don't count. Required named parameters count 2 each (key + value). Slurpy parameters don't count either because they accept empty lists.</p>
<p><i>$info</i><i>-&gt;args_max</i></p>
<p>Returns the maximum number of arguments this function accepts. This is computed as follows: If there are any named or slurpy parameters, the result is &quot;Inf&quot;. Otherwise the result is the number of all invocants and positional parameters.</p>
<p><i>$info</i><i>-&gt;invocant</i></p>
<p>Similar to &quot;$info-&gt;invocants&quot; above: Returns &quot;undef&quot; if the number of invocants is 0, a parameter object for the invocant if there is exactly 1, and throws an exception otherwise.</p>
<p><i>Parameter Objects</i></p>
<p>Many of the methods described above return parameter objects. These objects have two methods: &quot;name&quot;, which returns the name of the parameter (as a plain string), and &quot;type&quot;, which returns the corresponding type constraint object (or undef if there was no type specified).</p>
<p>This should be invisible if you don't care about types because the objects also overload stringification to call &quot;name&quot;. That is, if you treat parameter objects like strings, they behave like strings (i.e. their names).</p> <h2>SEE ALSO</h2>
<p>Function::Parameters</p> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013, 2016 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
