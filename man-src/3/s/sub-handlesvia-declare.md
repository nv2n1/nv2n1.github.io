---
title: "Sub::HandlesVia::Declare(3)"
name: "sub-handlesvia-declare"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-declare/"
description: "Sub::HandlesVia::Declare – declare delegations at compile-time"
---

<p>Sub::HandlesVia::Declare – declare delegations at compile-time</p> <h2>SYNOPSIS</h2>
<pre><code> use Sub::HandlesVia::Declare( $attr, $via =&gt; %delegations );</code></pre><p>This is roughly equivalent to the following:</p><pre><code> use Sub::HandlesVia qw(delegations);
 
 BEGIN {
   delegations(
     attribute    =&gt; $attr,
     handles_via  =&gt; $via,
     handles      =&gt; \%delegations,
   );
 };</code></pre><p>Except it doesn't import the "delegations" function into your namespace.</p><h2>DESCRIPTION</h2>
<p>Useful for Object::Pad and kind of nice for Class::Tiny. Basically any class builder than does its stuff at compile time.</p> <h3>Object::Pad</h3>
<pre> use Object::Pad;
 
 class Kitchen {
   has @foods;
   use Sub::HandlesVia::Declare '@foods', Array =&gt; (
     all_foods =&gt; 'all',
     add_food  =&gt; 'push',
   );
 }
</pre>
<p>If an attribute begins with a '@' or '%', $via can be omitted.</p>

<pre> use Object::Pad;
 
 class Kitchen {
   has @foods;
   use Sub::HandlesVia::Declare '@foods', (
     all_foods =&gt; 'all',
     add_food  =&gt; 'push',
   );
 }
</pre> <h3>Class::Tiny</h3>
<pre> package Kitchen;
 use Class::Tiny {
   foods  =&gt; sub { [] },
   drinks =&gt; sub { [ 'water' ] },
 };
 use Sub::HandlesVia::Declare 'foods', Array =&gt; (
   all_foods  =&gt; 'all',
   add_food   =&gt; 'push',
 );
 use Sub::HandlesVia::Declare 'drinks', Array =&gt; (
   all_drinks =&gt; 'all',
   add_drink  =&gt; 'push',
 );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
