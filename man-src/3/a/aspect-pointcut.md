---
title: "Aspect::Pointcut(3)"
name: "aspect-pointcut"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut/"
description: "Aspect::Pointcut – API for determining which events should be hooked"
---

<p>Aspect::Pointcut – API for determining which events should be hooked</p> <h2>DESCRIPTION</h2>
<p>Aspect-Oriented Programming implementations draw much of their power from the flexibility that can be applied to when a function call should or should not be hooked.</p>
<p><b>Aspec::Pointcut</b> provides a robust and powerful API for defining the rules for when a function call should be hooked, and then applying the rules as optimally as possible. This optimisation is particularly important for any pure-Perl implementation, which cannot hook deeply into the underlying virtual machine as you might with a Java or Perl XS-based implementation.</p>
<p>A running program can be seen as a collection of events. Events like a sub returning from a call, or a package being used. These are called join points. A pointcut defines a set of join points, taken from all the join points in the program. Different pointcut classes allow you to define the set in different ways, so you can target the exact join points you need.</p>
<p>Pointcuts are constructed as trees; logical operations on pointcuts with one or two arguments (not, and, or) are themselves pointcut operators. You can construct them explicitly using object syntax, or you can use the convenience functions exported by Aspect and the overloaded operators &quot;!&quot;, &quot;&amp;&quot; and &quot;|&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; constructor creates new pointcut objects.</p>
<p>All pointcut classes define their own rules around the parameters that are provided, but once created these pointcuts can then all be mixed together in an arbitrary fashion.</p>
<p>Note: Unlike most Perl objects the default and recommended underlying datatype for pointcut objects is an &quot;ARRAY&quot; reference rather than &quot;HASH&quot; references. This is done because pointcut code can directly impact the speed of function calls, and so is extremely performance sensitive.</p> <h3>match_all</h3>
<pre>  my @fully_resolved_function_names = $pointcut-&gt;match_all;
</pre>
<p>The &quot;match_all&quot; method is the primary compile-time function called on the pointcut model by the core Aspect library.</p>
<p>It will examine the list of all loaded functions and identify those which could potentially match, and will need to have hooks installed to intercept calls to those functions.</p>
<p>These functions will not necesarily all result in Aspect code being run. Some functions may be called in all cases, but often further run-time analyis needs to be done before we can be sure the particular function call respresents a match.</p>
<p>Returns a list of fully-resolved function names (e.g. &quot;Module::Name::function&quot;)</p> <h3>match_define</h3>
<pre>  my $should_hook = $pointcut-&gt;match_define;
</pre>
<p>At compile time, the only common factor in predicting the future state of a function call is the name of the function itself.</p>
<p>The &quot;match_define&quot; method is called on the pointcut for each theoretically-matchable function in the entire Perl namespace that part of an ignored namespace, passing a single parameter of the fully-resolved function name.</p>
<p>The method will determine if the function <b>might</b> match, and needs to be hooked for further checking at run-time, potentially calling &quot;match_define&quot; on child objects as well.</p>
<p>Returns true if the function might match the pointcut, or false if the function can never possibly match the pointcut and should never be checked at run-time.</p> <h3>compile_weave</h3>
<p>The &quot;compile_weave&quot; method generates a custom function that is used to test if a particular named function should be hooked as a potential join point.</p> <h3>compile_runtime</h3>
<p>The &quot;compile_runtime&quot; method generates a custom function that is used to test if a particular named function should be hooked as a potential join point.</p> <h3>match_contains</h3>
<pre>  my $calls = $pointcut-&gt;match_contains('Aspect::Pointcut::Call');
</pre>
<p>The &quot;match_contains&quot; method provides a convenience for the validation and optimisation systems. It is used to check for the existance of a particular condition type anywhere within the pointcut object tree.</p>
<p>Returns the number of instances of a particular pointcut type within the tree.</p> <h3>match_always</h3>
<pre>  my $always = $pointcut-&gt;match_contains('Aspect::Pointcut::Throwing');
</pre>
<p>The &quot;match_always&quot; method provides a convenience for the validation and optimisation systems. It is used to check that a particular condition type will be tested at least once for a matching join point, regardless of which path the match takes through branching pointcut logic.</p>
<p>Returns true if an expression type is encounter at least once in all branches, or false if there is any branch path that can be taken in which the condition won't be encountered.</p> <h3>curry_runtime</h3>
<pre>  my $optimized_pointcut = $raw_pointcut-&gt;curry_runtime;
</pre>
<p>In a production system, pointcut declarations can result in large and complex <b>Aspect::Pointcut</b> object trees.</p>
<p>Because this tree can contain a large amount of structure that is no longer relevant at run-time, it can end up making a long series of prohibitively expensive cascading method or function calls before every single regular function call.</p>
<p>To reduce this cost down to something more reasonable, pointcuts are run through a currying process (see &lt;http://en.wikipedia.org/wiki/Currying&gt;).</p>
<p>A variety of optimisations are used to simplify boolean nesting, to remove tests that are irrelevant once the compile-time hooks have all been set up, and to remove other tests that the currying process can determine will never need to be tested.</p>
<p>The currying process will generate and return a new pointcut tree that is independent from the original, and that can perform a match test at the structurally minimum computational cost.</p>
<p>Returns a new optimised <b>Aspect::Pointcut</b> object if any further testing needs to be done at run-time for the pointcut. Returns null (&quot;undef&quot; in scalar context or &quot;()&quot; in list context) if the pointcut can be curried away to nothing, and no further testing needs to be done at run-time.</p> <h3>curry_weave</h3>
<p>The &quot;curry_weave&quot; method is similar to the &quot;curry_runtime&quot; method, except that instead of reducing the pointcut to only elements that are relevant at run-time, it reduces the pointcut to only elements that are relevant at weave time.</p>
<p>By remove purely run-time elements, the compile weave test code is made both faster and more accurate (some complicated situations can occur when there is a Aspect::Pointcut::Not in the tree).</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
