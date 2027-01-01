---
title: "Sub::HandlesVia::Manual::WithMite(3)"
name: "sub-handlesvia-manual-withmite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withmite/"
description: "Sub::HandlesVia::Manual::WithMite – using Sub::HandlesVia with Mite"
---

<p>Sub::HandlesVia::Manual::WithMite – using Sub::HandlesVia with Mite</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Kitchen {
   use MyApp::Mite;
   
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
 }</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>Mite 0.009000 and above have built-in &quot;handles_via&quot; support. Mite will co-operate with Sub::HandlesVia to implement &quot;handles_via&quot; and avoid your project having a Sub::HandlesVia dependency!</p> <h3>Which Methods Can Be Delegated To?</h3>
<p>The &quot;handles_via&quot; option indicates which library of methods should be available. Valid values include Array, Blessed, Bool, Code, Counter, Enum, Hash, Number, Scalar, and String.</p>
<p>An arrayref can be provided for &quot;handles_via&quot;, though many of the options are conceptually contradictory.</p>

<pre> handles_via =&gt; [ 'Number', 'Scalar' ]
</pre> <h3>&quot;use Sub::HandlesVia&quot;</h3>
<p>Mite goes to a lot of effort to avoid you needing to &quot;use Sub::HandlesVia&quot; directly in your classes and roles, and thus avoid you needing to add it as a dependency.</p>
<p>However, there are edge cases that it might not handle. In these cases, you should be able to &quot;use SubHandlesVia&quot; in your code <i>after</i> your &quot;use MyApp::Mite&quot; and Sub::HandlesVia will intervene and make things work. This adds a dependency on Sub::HandlesVia though.</p>

<pre> package MyApp::Kitchen {
   use MyApp::Mite;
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
</pre>
<p>Now Mite will no longer generate &quot;add_food&quot; and &quot;find_food&quot; methods in your <i>Kitchen.pm.mite.pm</i> file when you run &quot;mite compile&quot;. Instead, Sub::HandlesVia will generate them at run-time when your application runs.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Misc advanced documentation: Sub::HandlesVia::Manual::Advanced.</p>
<p>Sub::HandlesVia, Mite.</p>
<p>Documentation for delegatable methods: Sub::HandlesVia::HandlerLibrary::Array, Sub::HandlesVia::HandlerLibrary::Blessed, Sub::HandlesVia::HandlerLibrary::Bool, Sub::HandlesVia::HandlerLibrary::Code, Sub::HandlesVia::HandlerLibrary::Counter, Sub::HandlesVia::HandlerLibrary::Enum, Sub::HandlesVia::HandlerLibrary::Hash, Sub::HandlesVia::HandlerLibrary::Number, Sub::HandlesVia::HandlerLibrary::Scalar, and Sub::HandlesVia::HandlerLibrary::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
