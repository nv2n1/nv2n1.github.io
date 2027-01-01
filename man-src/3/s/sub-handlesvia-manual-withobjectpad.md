---
title: "Sub::HandlesVia::Manual::WithObjectPad(3)"
name: "sub-handlesvia-manual-withobjectpad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withobjectpad/"
description: "Sub::HandlesVia::Manual::WithObjectPad – using Sub::HandlesVia with Object::Pad"
---

<p>Sub::HandlesVia::Manual::WithObjectPad – using Sub::HandlesVia with Object::Pad</p> <h2>SYNOPSIS</h2>
<pre><code> use Object::Pad;
 
 class Kitchen {
   field @foods;
   use Sub::HandlesVia::Declare '@foods', Array =&gt; (
     all_foods =&gt; 'all',
     add_food  =&gt; 'push',
   );
 }</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>Experimental Object::Pad support is provided by Sub::HandlesVia, including for array and hash fields.</p>
<p>Object::Pad classes are &quot;sealed&quot; after compile time, preventing new methods from being installed at run-time. (It's actually trivially easy to add them at runtime, but not using the API provided by the Object::Pad MOP, so we don't do that.) This is why Sub::Handles::Declare is used, as it creates delegated methods at compile-time.</p>
<p>The first argument is the field name, including its sigil.</p>
<p>The second argument is the handler library. If the field name begins with a '@' or '%', this is implied to be &quot;Array&quot;/&quot;Hash&quot;.</p>

<pre> use Object::Pad;
 
 class Kitchen {
   field @foods;
   use Sub::HandlesVia::Declare '@foods', (
     all_foods =&gt; 'all',
     add_food  =&gt; 'push',
   );
 }
</pre>
<p>The third argument is a hash of methods to delegate.</p> <h3>Which Methods Can Be Delegated To?</h3>
<p>The second parameter (&quot;Array&quot; in the synopsis) indicates which library of methods should be available. Valid values include Array, Blessed, Bool, Code, Counter, Enum, Hash, Number, Scalar, and String.</p>
<p>An arrayref can be provided, though many of the options are conceptually contradictory.</p>

<pre> use Sub::HandlesVia::Declare 'num', [ 'Number', 'Scalar' ] =&gt; (
   ...,
 );
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia, Sub::HandlesVia::Declare.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
