---
title: "PDL::Tips(3)"
name: "pdl-tips"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-tips/"
description: "PDL::Tips – Small tidbits of useful arcana. Programming tidbits and such."
---

<p>PDL::Tips – Small tidbits of useful arcana. Programming tidbits and such.</p> <h2>SYNOPSIS</h2>
<pre><code>        use PDL;
        # Whatever happens here.</code></pre><h2>DESCRIPTION</h2>
<p>This page documents useful idioms, helpful hints and tips for using Perl Data Language v2.0.</p> <h3>Help</h3>
<p>Use &quot;help help&quot; within <i>perldl</i> or use the &quot;pdldoc&quot; program from the command line for access to the PerlDL documentation. For fuzzy searching within <i>perldl</i>, use the &quot;apropos&quot; command to find all instances of the search term in the documentation. See PDL::FAQ Q:7.1 for an example.</p> <h3>Indexing idioms</h3>
<p>The following code normalizes a bunch of vectors in $x. This works regardless of the dimensionality of $x.</p>

<pre>        $x /= $x-&gt;sumover-&gt;dummy(0);
</pre> <h3>What is actually happening?</h3>
<p>If you want to see what the code is actually doing, try the command</p>

<pre>        PDL::Core::set_debugging(1);
</pre>
<p>somewhere. This spews out a huge amount of debug info for PDL into STDOUT. Plans for the future include making it possible to redirect the output, and also making it possible to select messages with more precision.</p>
<p>Many of the messages come from &quot;lib/PDL/Core/pdlapi.c&quot; and you can look at the source to see what is going on.</p>
<p>If you have any extra time to work on these mechanisms, inform the pdl-porters mailing list.</p> <h3>Memory savings</h3>
<p>If you are running recursively something that selects certain indices of a large ndarray, like</p>

<pre>        while (1) {
                $inds = where($x&gt;0);
                $x = $x-&gt;index($inds);
                $y = $y-&gt;index($inds);
                func($y,$x);
        }
</pre>
<p>If you are not writing to $y, it saves a lot of memory to change this to</p>

<pre>                $y = $y-&gt;index($inds)-&gt;sever;
</pre>
<p>The new method &quot;sever&quot; is a causes the write-back relation to be forgotten. It is like &quot;copy&quot; except it changes the original ndarray and returns it.</p>
<p>Of course, the probably best way to do the above is</p>

<pre>        $inds = xvals ($x-&gt;long);
        while (1) {
                $inds0 = where($x&gt;0);
                $inds1 = $inds-&gt;index($inds)-&gt;sever;
                $x = $a0-&gt;index($inds1);
                $y = $y-&gt;index($inds1)-&gt;sever;
                func($y,$x);
        }
</pre>
<p>which doesn't save all the temporary instances of $x in memory.</p> <h3>PP speed</h3>
<p>If you really want to write speedy PP code, the first thing you need to do is to make sure that your C compiler is allowed to do the necessary optimizations.</p>
<p>What this means is that you have to allow as many variables as possible to go into registers:</p>

<pre>        loop(a) %{
                $a() += $COMP(foo_member) * $b()
        %}
</pre>
<p>expands to</p>

<pre>        for(i=0; i&lt;10000; i++) {
                a[i] += __privtrans-&gt;foo_member * b[i];
        }
</pre>
<p>is about the worst you can do, since your C compiler is not allowed to assume that &quot;a&quot; doesn't clobber &quot;foo_member&quot; which completely inhibits vectorization. Instead, do</p>

<pre>        float foo = $COMP(foo_member);
        loop(a) %{
                $a() += foo * $b();
        %}
</pre>
<p>This is not a restriction caused by PP but by ANSI C semantics. Of course, we could copy the struct into local variables and back but that could cause very strange things sometimes.</p>
<p>There are many other issues on organizing loops.</p>
<p>We are currently planning to make PP able to do fixed-width things as well as physical ndarrays (where looping over the first dimensions would be cheaper as there are less distinct increments, which might make a difference on machines with a small number of registers).</p> <h2>AUTHOR</h2>
<p>Copyright (C) Tuomas J. Lukka 1997. All rights reserved. Duplication in the same form and printing a copy for yourself allowed.</p>
