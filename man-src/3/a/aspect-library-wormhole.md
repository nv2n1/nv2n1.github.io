---
title: "Aspect::Library::Wormhole(3)"
name: "aspect-library-wormhole"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-library-wormhole/"
description: "Aspect::Library::Wormhole – A wormhole between call frames"
---

<p>Aspect::Library::Wormhole – A wormhole between call frames</p> <h2>SYNOPSIS</h2>
<pre><code>  package A;
  sub new { bless {}, shift }
  sub a { B-&gt;new-&gt;b }
  
  package B;
  sub new { bless {}, shift }
  sub b { C-&gt;new-&gt;c }
  
  package C;
  sub new { bless {}, shift }
  sub c { ref pop }
  
  package main;
  
  print ref A-&gt;new-&gt;a; # without aspect, prints C
  
  use Aspect::Library::Wormhole;
  aspect Wormhole =&gt; 'A::a', 'C::c';
  print ref A-&gt;new-&gt;a; # with aspect, prints A</code></pre><h2>DESCRIPTION</h2>
<p>A reusable aspect for passing objects down a call flow, without adding extra arguments to the frames between the source and the target. It is a tool for acquiring implicit context.</p>
<p>Suppose &quot;A::a()&quot; calls &quot;B::b()&quot; calls &quot;C::c()&quot;... until &quot;Z::z()&quot;.</p>
<p>All is well, until one day you get a requirement with a crosscutting implication- &quot;Z::Z()&quot; requires one extra argument. It requires an instance of the class &quot;A&quot;. The very same instance on which the method &quot;a()&quot; was called, high up the call chain of &quot;Z::z()&quot;.</p>
<p>Without this aspect you can either add a global $Current_A (very problematic), or make &quot;A::a()&quot; send &quot;B::b()&quot; its $self, make &quot;B::b()&quot; pass it on to &quot;C::c()&quot;, and so on until &quot;Z::z()&quot;. You are forced to add many arguments to many methods.</p>
<p>Show me a developer who has never encountered this situation: you need to add an argument to a long call flow, just because someone at the bottom needs it, yet only someone on the top has it. The monkey code required <i>on each call frame</i> in the call flow, <i>for each argument</i> that <i>each target</i> requires, is suffering from <b>EEK</b>- Extraneous Embedded Knowledge (&lt;http://citeseer.ist.psu.edu/254612.html&gt;).</p>
<p>The code for the frames between the two ends of the wormhole, knows more about the world than it should. This extraneous knowledge is embedded in each method on the call flow, and there is no easy way to remove it.</p>
<p>This aspect removes the EEK by allowing you to setup a wormhole between the source and target frames in the call flow. The only effect the wormhole has on the call flow, is that the target gets called with one extra argument: the calling source object. Thus the target acquires implicit context.</p>
<p>So this wormhole:</p>

<pre>  aspect Wormhole =&gt; 'A::a', 'Z::z';
</pre>
<p>Means: before the method &quot;Z::z()&quot; is called, <i>if</i> &quot;A::a()&quot; exists in the call flow, <i>then</i> append one argument to the argument list of &quot;Z::z()&quot;. The argument appended is the calling &quot;A&quot; object.</p>
<p>No method in the call flow is required to pass the source object, but &quot;Z::z()&quot; will still receive it.</p>

<pre>  +--------+                                       +--------+
  | source |    +--------+    +--------+           | target |
  +--------+--&gt; | B::b() |--&gt; | C::c() |--&gt; ...--&gt; +--------+
  | A::a() |    +--------+    +--------+           | Z::z() |
  +--------+                                       +--------+
      .                                                ,
      |                                               /|\
      |                                              / | \
      |                                                |
      +------------- The Bajoran Wormhole -------------+
</pre> <h2>USING</h2>
<p>The aspect constructor takes two pointcut specs, a source and a target. The spec can be a string (full sub name), a regex (sub will match if rexep matches), or a coderef (called with sub name, will match if returns true).</p>
<p>For example, this will append a calling &quot;Printer&quot; to any call to a sub defined on &quot;Page&quot;, if it is in the call flow of &quot;Printer::print&quot;:</p>

<pre>  aspect Wormhole =&gt; 'Printer::Print', qr/^Page::/;
</pre> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
