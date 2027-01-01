---
title: "Sub::HandlesVia::Manual::Advanced(3)"
name: "sub-handlesvia-manual-advanced"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-manual-advanced/"
description: "Sub::HandlesVia::Manual::Advanced – misc advanced documentation"
---

<p>Sub::HandlesVia::Manual::Advanced – misc advanced documentation</p> <h2>MANUAL</h2>
<p>The following information applies no matter which OO toolkit you are using.</p> <h3>Method Chaining</h3>
<p>Say you have the following</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
       'remove_food' =&gt; 'pop',
     },
</pre>
<p>Now &quot;$kitchen-&gt;remove_food&quot; will remove the last food on the list and return it. But what if we don't care about what food was removed? We just want to remove the food and discard it. You can do this:</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'add_food'    =&gt; 'push',
       'find_food'   =&gt; 'grep',
       'remove_food' =&gt; 'pop...',
     },
</pre>
<p>Now the &quot;remove_food&quot; method will return the kitchen object instead of returning the food. This makes it suitable for chaining method calls:</p>

<pre>  # remove the three most recent foods
  $kitchen-&gt;remove_food-&gt;remove_food-&gt;remove_food;
</pre> <h3>Delegating to CodeRefs</h3>
<p>You can delegate to coderefs:</p>

<pre>     handles_via =&gt; 'Array',
     handles    =&gt; {
       'find_healthiest' =&gt; sub { my $foods = shift; ... },
     }
</pre> <h3>Delegating to Named Methods</h3>
<p>The Sub::HandlesVia::HandlerLibrary::Blessed handler library allows you to delegate to named methods of a blessed object.</p>

<pre>     isa         =&gt; InstanceOf['HTTP::Tiny'],
     handles_via =&gt; 'Blessed',
     handles     =&gt; {
       'http_get'   =&gt; 'get',
       'http_post'  =&gt; 'post',
     },
</pre>
<p>However, in Moo, Moose, Mouse, and Mite, this kind of delegation is baked in, so you don't even need Sub::HandlesVia!</p>

<pre>     isa         =&gt; InstanceOf['HTTP::Tiny'],
     handles     =&gt; {
       'http_get'   =&gt; 'get',
       'http_post'  =&gt; 'post',
     },
</pre>
<p>Still, the Sub::HandlesVia::HandlerLibrary::Blessed handler library may still be useful if you wish to use other Sub::HandlesVia features like chaining, or if you're using a different OO toolkit.</p>
<p>An example of combining delegation to named methods with &quot;native trait&quot; style delegation... let's say &quot;FoodList&quot; is a class where instances are blessed arrayrefs of strings.</p>

<pre>     isa         =&gt; InstanceOf['FoodList'],
     handles_via =&gt; 'Array', 'Blessed',
     handles     =&gt; {
       'find_food'             =&gt; 'grep',
       'find_healthiest_food'  =&gt; 'find_healthiest',
     },
</pre>
<p>Now &quot;$kitchen-&gt;find_food($coderef)&quot; does this (which breaks encapsulation ):</p>

<pre>  my @result = grep $coderef-&gt;(), @{ $kitchen-&gt;food };
</pre>
<p>But because &quot;find_healthiest&quot; isn't one of the methods offered by Sub::HandlesVia::HandlerList::Array, Sub::HandlesVia assumes you want to call it on the arrayref like a proper method, so &quot;$kitchen-&gt;find_healthiest_food&quot; does this:</p>

<pre>  $kitchen-&gt;food-&gt;find_healthiest
</pre>
<p>It can be useful to be explicit about which methods you wish to delegate to a &quot;native trait&quot; style array and which are named methods to be called on a blessed object:</p>

<pre>     isa         =&gt; InstanceOf['FoodList'],
     handles_via =&gt; [ 'Array', 'Blessed' ],
     handles     =&gt; {
       'find_food'             =&gt; 'Array-&gt;grep',
       'find_healthiest_food'  =&gt; 'Blessed-&gt;find_healthiest',
     },
</pre>
<p>See &quot;Delegating to Multiple Handler Libraries&quot;.</p> <h3>Curried Arguments</h3>
<p>All this talk of food is making me hungry, but as much as I'd like to eat a curry right now, that's not the kind of currying we're talking about.</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'get_food'   =&gt; 'get',
     },
</pre>
<p>&quot;$kitchen-&gt;get_food(0)&quot; will return the first item on the list. &quot;$kitchen-&gt;get_food(1)&quot; will return the second item on the list. And so on.</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'first_food'   =&gt; [ 'get' =&gt; 0 ],
       'second_food'  =&gt; [ 'get' =&gt; 1 ],
     },
</pre>
<p>I think you already know what this does. Right?</p>
<p>And yes, currying works with coderefs.</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'blargy'       =&gt; [ sub { ... }, @curried ],
     },
</pre> <h3>Looser Argument Checking</h3>
<p>Sub::HandlesVia tries to be strict by default. For example, if your attribute specifies &quot;isa =&gt; ArrayRef[Int]&quot; then your method which delegates to &quot;push&quot; will check that its arguments are integers.</p>
<p>You can tell it to be less rigourous checking method arguments using the &quot;~&quot; prefix:</p>

<pre>     handles_via =&gt; 'Array',
     handles     =&gt; {
       'find_food'   =&gt; '~grep',
     },
</pre> <h3>Delegating to Multiple Handler Libraries</h3>
<p>Sometimes you may wish to pick methods to delegate to from multiple handler libraries. This is possible by setting &quot;handles_via&quot; to an arrayref.</p>

<pre>    isa         =&gt; ArrayRef|HashRef,
    handles_via =&gt; [ 'Array', 'Hash' ],
    handles     =&gt; {
      the_keys     =&gt; 'keys',
      ship_shape   =&gt; 'sort_in_place',
    }
</pre>
<p>Here you have an attribute which might be an arrayref or a hashref. When it's an arrayref, &quot;$object-&gt;ship_shape&quot; will work nicely, but &quot;$object-&gt;the_keys&quot; will fail badly.</p>
<p>Still, this sort of thing <i>can</i> kind of make sense if you have an object that overloads both &quot;@{}&quot; and &quot;%{}&quot;.</p>
<p>In particular, the Sub::HandlesVia::HandlerLibrary::Scalar library often makes sense to combine with the other libraries because strings, integers, numbers, booleans, and even arrayrefs, hashrefs, and coderefs, are all scalars.</p>
<p>Sometimes a method name will be ambiguous. For example, there's a &quot;get&quot; method for both hashes and arrays. In this case, the array one will win because you listed it first in &quot;handles_via&quot;.</p>
<p>But you can be specific:</p>

<pre>     isa         =&gt; ArrayRef|HashRef,
     handles_via =&gt; [ 'Array', 'Hash' ],
     handles     =&gt; {
       get_by_index =&gt; 'Array-&gt;get',
       get_by_key   =&gt; 'Hash-&gt;get',
     }
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
