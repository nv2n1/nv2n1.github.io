---
title: "Sub::HandlesVia::Manual::WithMoo(3)"
name: "sub-handlesvia-manual-withmoo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withmoo/"
description: "Sub::HandlesVia::Manual::WithMoo – using Sub::HandlesVia with Moo"
---

<p>Sub::HandlesVia::Manual::WithMoo – using Sub::HandlesVia with Moo</p> <h2>SYNOPSIS</h2>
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
 }</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>You should be able to use Sub::HandlesVia as a drop-in replacement for MooX::HandlesVia, which provides a similar feature, though has a more limited implementation. Sub::HandlesVia honours type constraints, plus it can mutate non-reference values.</p> <h3>Which Methods Can Be Delegated To?</h3>
<p>The &quot;handles_via&quot; option indicates which library of methods should be available. Valid values include Array, Blessed, Bool, Code, Counter, Enum, Hash, Number, Scalar, and String.</p>
<p>An arrayref can be provided for &quot;handles_via&quot;, though many of the options are conceptually contradictory.</p>

<pre> handles_via =&gt; [ 'Number', 'Scalar' ]
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h3>Potential load order bugs</h3>
<p>Unlike Moose, Moo doesn't really offer much of an API for extensions. As a result, most modules that provide extensions do so by wrapping the Moo keywords (especially &quot;has&quot;). Sub::HandlesVia is no exception to this. If you are using multiple Moo extensions, you may need to adjust the order you &quot;use&quot; them for them to work properly together. In some combinations, there may be no order that fully works!</p>
<p>Some known modules that should be imported <i>before</i> Sub::HandlesVia if you're using them: MooX::Should.</p>
<p>Some known modules that should be imported <i>after</i> Sub::HandlesVia if you're using them: MooX::ProtectedAttributes.</p>
<p>Some known modules that conflict with Sub::HandlesVia: none so far!</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
