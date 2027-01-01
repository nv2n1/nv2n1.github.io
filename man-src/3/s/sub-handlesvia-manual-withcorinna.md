---
title: "Sub::HandlesVia::Manual::WithCorinna(3)"
name: "sub-handlesvia-manual-withcorinna"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-withcorinna/"
description: "Sub::HandlesVia::Manual::WithCorinna – using Sub::HandlesVia with the \"class\" keyword"
---

<p>Sub::HandlesVia::Manual::WithCorinna – using Sub::HandlesVia with the &quot;class&quot; keyword</p> <h2>SYNOPSIS</h2>
<pre><code> use v5.038;
 use experimental 'class';
 
 class Kitchen {
   field $foods :param = [];
   method foods () { return $foods }
   method _set_foods ($new) { $foods = $new }
   use Sub::HandlesVia::Declare [ 'foods', '_set_foods', sub { [] } ],
     Array =&gt; (
       all_foods =&gt; 'all',
       add_food  =&gt; 'push',
       eat_all   =&gt; 'reset',
     );
 }
 
 my $kitchen = Kitchen-&gt;new;
 $kitchen-&gt;add_food( 'apples' );
 $kitchen-&gt;add_food( 'carrots' );
 
 say "I have:";
 say "- $_" for $kitchen-&gt;all_foods;
 
 say "Now I will eat them all!";
 $kitchen-&gt;eat_all;</code></pre><h2>MANUAL</h2>
<p>Sub::HandlesVia allows you to delegate methods from your class to the values of your objects' attributes.</p>
<p>Conceptually, it allows you to define &quot;$object-&gt;push_number($n)&quot; to be a shortcut for &quot;$object-&gt;numbers-&gt;push($n)&quot; except that &quot;$object-&gt;numbers&quot; is an arrayref, so doesn't have methods you can call on it like &quot;push&quot;.</p>
<p>Sub::HandlesVia provides support for the Perl 5.38+ &quot;class&quot; keyword via Sub::HandlesVia::Declare.</p>
<p>As of the current version, you need to provide a &quot;getter&quot; and &quot;setter&quot; method to allow Sub::HandlesVia to access the attribute's value. It's also recommended to provide a coderef that Sub::HandlesVia can use to &quot;reset&quot; the value.</p> <h3>Which Methods Can Be Delegated To?</h3>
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
