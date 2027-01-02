---
title: "PDL::Graphics::State(3)"
name: "pdl-graphics-state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-state/"
description: "State – A package to keep track of plotting commands"
---

<p>State – A package to keep track of plotting commands</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::Graphics::State;</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple, at present almost trivial, package to keep track of the current set of plotting commands.</p> <h2>USAGE</h2>
<p>You create a new object by calling the &quot;new&quot; operator</p>

<pre>  $state = PDL::Graphics::State-&gt;new();
</pre>
<p>Then for each new command you call &quot;add&quot; on this object so that for a call to &quot;line&quot; of the form</p>

<pre>  line $x, $y, $opt;
</pre>
<p>the call to &quot;add&quot; would be like</p>

<pre>  $state-&gt;add(\&amp;line, 'line', [$x, $y], $opt);
</pre>
<p>which is stored internally as:</p>

<pre>  [\&amp;line, 'line', [$x, $y], $opt]
</pre>
<p>The state can later be extracted using &quot;get&quot; which returns the state object which is an array of anonymous arrays like the one above where the first object is a reference to the function, the second an anomymous array of arguments to the function and finally an anonymous hash with options to the command.</p>
<p>If you know the order in which you inserted commands they can be removed by calling &quot;remove&quot; with the number in the stack. No further interaction is implemented except &quot;clear&quot; which clears the stack and &quot;copy&quot; which returns a &quot;deep&quot; copy of the state.</p> <h2>AUTHOR</h2>
<p>Jarle Brinchmann (jarle@astro.ox.ac.uk) after some prodding by Karl Glazebrook.</p>
<p>All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
