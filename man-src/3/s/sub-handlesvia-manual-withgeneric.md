---
title: "Sub::HandlesVia::Manual::WithGeneric(3)"
name: "sub-handlesvia-manual-withgeneric"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withgeneric/"
description: "Sub::HandlesVia::Manual::WithGeneric – using Sub::HandlesVia with generic Perl classes"
---

<p>Sub::HandlesVia::Manual::WithGeneric – using Sub::HandlesVia with generic Perl classes</p> <h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>For Moose and Mouse, Sub::HandlesVia can use their metaobject protocols to grab an attribute's definition and install the methods it needs to. For Moo, it can wrap &quot;has&quot; and do its stuff that way. For other classes, you need to be more explicit and tell it what methods to delegate to what attributes.</p>

<pre> package Kitchen {
   
   # constructor
   sub new {
     my ( $class, %arg ) = @_;
     $arg{food} ||= [];
     return bless( \%arg, $class );
   }
   
   # getter/setter for `food`
   sub food {
     (@_ == 1) ? $_[0]{food} : ( $_[0]{food} = $_[1] );
   }
   
   use Sub::HandlesVia qw( delegations );
   
   delegations(
     attribute   =&gt; 'food'
     handles_via =&gt; 'Array',
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
     },
   );
 }
</pre>
<p>Setting &quot;attribute&quot; to &quot;food&quot; means that when Sub::HandlesVia needs to get the food list, it will call &quot;$kitchen-&gt;food&quot; and when it needs to set the food list, it will call &quot;$kitchen-&gt;food($value)&quot;. If you have separate getter and setter methods, just do:</p>

<pre>     attribute   =&gt; [ 'get_food', 'set_food' ],
</pre>
<p>Or if you don't have any accessors and want Sub::HandlesVia to directly access the underlying hashref:</p>

<pre>     attribute   =&gt; '{food}',
</pre>
<p>Or maybe you have a setter, but want to use hashref access for the getter:</p>

<pre>     attribute   =&gt; [ '{food}', 'set_food' ],
</pre>
<p>Or maybe you still want direct access for the getter, but your object is a blessed arrayref instead of a blessed hashref:</p>

<pre>     attribute   =&gt; [ '[7]', 'set_food' ],
</pre>
<p>Or maybe your needs are crazy unique:</p>

<pre>     attribute   =&gt; [ \&amp;getter, \&amp;setter ],
</pre>
<p>The coderefs are passed the instance as their first argument, and the setter is also passed a value to set.</p>
<p>Really, I don't think there's any object system that this won't work for!</p>
<p>If you supply an arrayref with a getter and setter, it's also possible to supply a third argument which is a coderef or string which will be called as a method if needing to &quot;reset&quot; the value. This can be thought of like a default or builder.</p>
<p>(The &quot;delegations&quot; function can be imported into Moo/Mouse/Moose classes too, in which case the &quot;attribute&quot; needs to be the same attribute name you passed to &quot;has&quot;. You cannot use a arrayref, coderef, hash key, or array index.)</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
