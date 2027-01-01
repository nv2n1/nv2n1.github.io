---
title: "Sub::HandlesVia(3)"
name: "sub-handlesvia"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia/"
description: "Sub::HandlesVia – alternative handles_via implementation"
---

<p>Sub::HandlesVia – alternative handles_via implementation</p> <h2>SYNOPSIS</h2>
<pre><code> package Kitchen {
   use Moo;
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
 my $kitchen = Kitchen-&gt;new;
 $kitchen-&gt;add_food('Bacon');
 $kitchen-&gt;add_food('Eggs');
 $kitchen-&gt;add_food('Sausages');
 $kitchen-&gt;add_food('Beans');
 
 my @foods = $kitchen-&gt;find_food(sub { /^B/i });</code></pre><h2>DESCRIPTION</h2>
<p>If you've used Moose's native attribute traits, or MooX::HandlesVia before, you should have a fairly good idea what this does.</p>
<p>Why re-invent the wheel? Well, this is an implementation that should work okay with Moo, Moose, Mouse, and any other OO toolkit you throw at it. One ring to rule them all, so to speak.</p>
<p>For details of how to use it, see the manual.</p>
<dl> 
<dt>Sub::HandlesVia::Manual::WithMoo</dt> 
<dd>How to use Sub::HandlesVia with Moo and Moo::Role.</dd> 
<dt>Sub::HandlesVia::Manual::WithMoose</dt> 
<dd>How to use Sub::HandlesVia with Moose and Moose::Role.</dd> 
<dt>Sub::HandlesVia::Manual::WithMouse</dt> 
<dd>How to use Sub::HandlesVia with Mouse and Mouse::Role.</dd> 
<dt>Sub::HandlesVia::Manual::WithMite</dt> 
<dd>How to use Sub::HandlesVia with Mite.</dd> 
<dt>Sub::HandlesVia::Manual::WithClassTiny</dt> 
<dd>How to use Sub::HandlesVia with Class::Tiny.</dd> 
<dt>Sub::HandlesVia::Manual::WithObjectPad</dt> 
<dd>How to use Sub::HandlesVia with Object::Pad classes.</dd> 
<dt>Sub::HandlesVia::Manual::WithGeneric</dt> 
<dd>How to use Sub::HandlesVia with other OO toolkits, and hand-written Perl classes.</dd>
</dl>
<p>Note: as Sub::HandlesVia needs to detect which toolkit you are using, and often needs to detect whether your package is a class or a role, it needs to be loaded <i>after</i> Moo/Moose/Mouse/etc. Your &quot;use Moo&quot; or &quot;use Moose::Role&quot; or whatever needs to be <i>before</i> your &quot;use Sub::HandlesVia&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p>
<p>(There are known bugs for Moose native types that do coercion.)</p> <h2>SEE ALSO</h2>
<p>Guides for use with different OO toolkits: Sub::HandlesVia::Manual::WithMoo, Sub::HandlesVia::Manual::WithMoose, Sub::HandlesVia::Manual::WithMouse, Sub::HandlesVia::Manual::WithMite, Sub::HandlesVia::Manual::WithClassTiny, Sub::HandlesVia::Manual::WithObjectPad, Sub::HandlesVia::Manual::WithGeneric.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p>
<p>Other implementations of the same concept: Moose::Meta::Attribute::Native, MouseX::NativeTraits, and MooX::HandlesVia with Data::Perl.</p>
<p>Comparison of those: Sub::HandlesVia::Manual::Comparison</p>
<p>Sub::HandlesVia::Declare is a helper for declaring Sub::HandlesVia delegations at compile-time, useful for Object::Pad and (to a lesser extent) Class::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
