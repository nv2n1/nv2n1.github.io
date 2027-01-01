---
title: "Sub::HandlesVia::Manual::WithMouse(3)"
name: "sub-handlesvia-manual-withmouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withmouse/"
description: "Sub::HandlesVia::Manual::WithMouse – using Sub::HandlesVia with Mouse"
---

<p>Sub::HandlesVia::Manual::WithMouse – using Sub::HandlesVia with Mouse</p> <h2>SYNOPSIS</h2>
<pre><code> package Kitchen {
   use Mouse;
   use Sub::HandlesVia;
   use Types::Standard qw( ArrayRef Str );
   
   has food =&gt; (
     is          =&gt; 'ro',
     isa         =&gt; ArrayRef[Str],
     handles_via =&gt; 'Array',
     default     =&gt; sub { [] },
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
     },
   );
 }
(If you have a mouse in your kitchen, that might not be very hygienic.)</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>You should be able to use Sub::HandlesVia as a drop-in replacement for MouseX::NativeTraits, just replacing &quot;traits =&gt; ['Array']&quot; in an attribute definition with &quot;handles_via =&gt; 'Array'&quot;.</p> <h3>Usage in Mouse Roles</h3>
<p>Mouse roles are only partially supported.</p>

<pre> package R1 {
   use Mouse:Role;
 }
 
 package R2 {
   use Mouse:Role;
   use Sub::HandlesVia;
   
   # define some attributes with delegation
 }
 
 # This class is broken.
 package C1 {
   use Mouse;
   with 'R1', 'R2';
 }
 
 # This class should work.
 package C2 {
   use Mouse;
   with 'R1';
   with 'R2';
 }
</pre>
<p>For details, see &lt;https://github.com/tobyink/p5-sub-handlesvia/issues/9&gt;.</p>
<p>Patches to fix the issue are very welcome!</p> <h3>Which Methods Can Be Delegated To?</h3>
<p>The &quot;handles_via&quot; option indicates which library of methods should be available. Valid values include Array, Blessed, Bool, Code, Counter, Enum, Hash, Number, Scalar, and String.</p>
<p>An arrayref can be provided for &quot;handles_via&quot;, though many of the options are conceptually contradictory.</p>

<pre> handles_via =&gt; [ 'Number', 'Scalar' ]
</pre> <h3>Mouse Native Types</h3>
<p>Although the synopsis shows Types::Standard being used for type constraints, Mouse native types should also work fine.</p>

<pre> package Kitchen {
   use Mouse;
   use Sub::HandlesVia;
   
   has food =&gt; (
     is          =&gt; 'ro',
     isa         =&gt; 'ArrayRef[Str]',
     handles_via =&gt; 'Array',
     default     =&gt; sub { [] },
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
     },
   );
 }
</pre> <h3>True MouseX::NativeTraits Drop-In Syntax</h3>
<p>Sub::HandlesVia will also recognize MouseX::NativeTraits-style &quot;traits&quot;. It will jump in and handle them before MouseX::NativeTraits notices!</p>

<pre> package Kitchen {
   use Mouse;
   use Sub::HandlesVia;
   
   has food =&gt; (
     is          =&gt; 'ro',
     isa         =&gt; 'ArrayRef[Str]',
     traits      =&gt; ['Array'],
     default     =&gt; sub { [] },
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
     },
   );
 }
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
