---
title: "Sub::HandlesVia::Manual::WithClassTiny(3)"
name: "sub-handlesvia-manual-withclasstiny"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withclasstiny/"
description: "Sub::HandlesVia::Manual::WithClassTiny – using Sub::HandlesVia with Class::Tiny"
---

<p>Sub::HandlesVia::Manual::WithClassTiny – using Sub::HandlesVia with Class::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code> package Kitchen;
 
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
 );</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p> <h3>Which Methods Can Be Delegated To?</h3>
<p>The second parameter (&quot;Array&quot; in the synopsis) indicates which library of methods should be available. Valid values include Array, Blessed, Bool, Code, Counter, Enum, Hash, Number, Scalar, and String.</p>
<p>An arrayref can be provided, though many of the options are conceptually contradictory.</p>

<pre> use Sub::HandlesVia::Declare 'num', [ 'Number', 'Scalar' ] =&gt; (
   ...,
 );
</pre> <h3>Run-Time Delegation</h3>
<p>Rather than using Sub::HandlesVia::Declare which operates at compile time, you can use the &quot;delegations&quot; function at run time. Which you choose is largely down to style and personal preference.</p>

<pre> package Kitchen;
 
 use Class::Tiny {
   foods  =&gt; sub { [] },
   drinks =&gt; sub { [ 'water' ] },
 };
 
 use Sub::HandlesVia qw( delegations );
 
 delegations(
   attribute    =&gt; 'foods',
   handles_via  =&gt; 'Array',
   handles      =&gt; {
     all_foods    =&gt; 'all',
     add_food     =&gt; 'push',
   },
 );
 
 delegations(
   attribute    =&gt; 'drinks',
   handles_via  =&gt; 'Array',
   handles      =&gt; {
     all_drinks   =&gt; 'all',
     add_drink    =&gt; 'push',
   },
 );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
