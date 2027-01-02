---
title: "Hash::AsObject(3)"
name: "hash-asobject"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-asobject/"
description: "Hash::AsObject – treat hashes as objects, with arbitrary accessors/mutators"
---

<p>Hash::AsObject – treat hashes as objects, with arbitrary accessors/mutators</p> <h2>SYNOPSIS</h2>
<pre><code>    $h = Hash::AsObject-&gt;new;
    $h-&gt;foo(123);
    print $h-&gt;foo;       # prints 123
    print $h-&gt;{'foo'};   # prints 123
    $h-&gt;{'bar'}{'baz'} = 456;
    print $h-&gt;bar-&gt;baz;  # prints 456</code></pre><h2>DESCRIPTION</h2>
<p>A Hash::AsObject is a blessed hash that provides read-write access to its elements using accessors. (Actually, they're both accessors and mutators.)</p>
<p>It's designed to act as much like a plain hash as possible; this means, for example, that you can use methods like &quot;DESTROY&quot; to get or set hash elements with that name. See below for more information.</p> <h2>METHODS</h2>
<p>The whole point of this module is to provide arbitrary methods. For the most part, these are defined at runtime by a specially written &quot;AUTOLOAD&quot; function.</p>
<p>In order to behave properly in all cases, however, a number of special methods and functions must be supported. Some of these are defined while others are simply emulated in AUTOLOAD.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $h = Hash::AsObject-&gt;new;
    $h = Hash::AsObject-&gt;new(\%some_hash);
    $h = Hash::AsObject-&gt;new(%some_other_hash);
    </pre> <p>Create a new Hash::AsObject.</p> <p>If called as an instance method, this accesses a hash element 'new':</p>  <pre>    $h-&gt;{'new'} = 123;
    $h-&gt;new;       # 123
    $h-&gt;new(456);  # 456
    </pre> </dd> 
<dt><b>isa</b></dt> 
<dd>This method cannot be used to access a hash element 'isa', because Hash::AsObject doesn't attempt to handle it specially.</dd> 
<dt><b>can</b></dt> 
<dd>Similarly, this can't be used to access a hash element 'can'.</dd> 
<dt><b>AUTOLOAD</b></dt> 
<dd> <pre>    $h-&gt;{'AUTOLOAD'} = 'abc';
    $h-&gt;AUTOLOAD;       # 'abc'
    $h-&gt;AUTOLOAD('xyz') # 'xyz'
    </pre> <p>Hash::AsObject::AUTOLOAD recognizes when AUTOLOAD is begin called as an instance method, and treats this as an attempt to get or set the 'AUTOLOAD' hash element.</p> </dd> 
<dt><b>DESTROY</b></dt> 
<dd> <pre>    $h-&gt;{'DESTROY'} = [];
    $h-&gt;DESTROY;    # []
    $h-&gt;DESTROY({}) # {}
    </pre> <p>&quot;DESTROY&quot; is called automatically by the Perl runtime when an object goes out of scope. A Hash::AsObject can't distinguish this from a call to access the element $h-&gt;{'DESTROY'}, and so it blithely gets (or sets) the hash's 'DESTROY' element; this isn't a problem, since the Perl interpreter discards any value that DESTROY returns when called automatically.</p> </dd> 
<dt><b>VERSION</b></dt> 
<dd>When called as a class method, this returns $Hash::AsObject::VERSION; when called as an instance method, it gets or sets the hash element 'VERSION';</dd> 
<dt><b>import</b></dt> 
<dd>Since Hash::AsObject doesn't export any symbols, this method has no special significance and you can safely call it as a method to get or set an 'import' element. <p>When called as a class method, nothing happens.</p> </dd>
</dl>
<p>The methods &quot;can()&quot; and &quot;isa()&quot; are special, because they're defined in the &quot;UNIVERSAL&quot; class that all packages automatically inherit from. Unfortunately, this means that you can't use Hash::AsObject to access elements 'can' and 'isa'.</p> <h2>CAVEATS</h2>
<p>No distinction is made between non-existent elements and those that are present but undefined. Furthermore, there's no way to delete an element without resorting to &quot;delete $h-&gt;{'foo'}&quot;.</p>
<p>Storing a hash directly into an element of a Hash::AsObject instance has the effect of blessing that hash into Hash::AsObject.</p>
<p>For example, the following code:</p>

<pre>    my $h = Hash::AsObject-&gt;new;
    my $foo = { 'bar' =&gt; 1, 'baz' =&gt; 2 };
    print ref($foo), &quot;\n&quot;;
    $h-&gt;foo($foo);
    print ref($foo), &quot;\n&quot;;
</pre>
<p>Produces the following output:</p>

<pre>    HASH
    Hash::AsObject
</pre>
<p>I could fix this, but then code like the following would throw an exception, because &quot;$h-&gt;foo($foo)&quot; will return a plain hash reference, not an object:</p>

<pre>    $h-&gt;foo($foo)-&gt;bar;
</pre>
<p>Well, I can make &quot;$h-&gt;foo($foo)-&gt;bar&quot; work, but then code like this won't have the desired effect:</p>

<pre>    my $foo = { 'bar' =&gt; 123 };
    $h-&gt;foo($foo);
    $h-&gt;foo-&gt;bar(456);
    print $foo-&gt;{'bar'};  # prints 123
    print $h-&gt;foo-&gt;bar;   # prints 456
</pre>
<p>I suppose I could fix <i>that</i>, but that's an awful lot of work for little apparent benefit.</p>
<p>Let me know if you have any thoughts on this.</p> <h2>BUGS</h2>
<p>Autovivification is probably not emulated correctly.</p>
<p>The blessing of hashes stored in a Hash::AsObject might be considered a bug. Or a feature; it depends on your point of view.</p> <h2>TO DO</h2>
<ul> <li>Add the capability to delete elements, perhaps like this:  <pre>    use Hash::AsObject 'deleter' =&gt; 'kill';
    $h = Hash::AsObject-&gt;new({'one' =&gt; 1, 'two' =&gt; 2});
    kill $h, 'one';
    </pre> <p>That might seem to violate the prohibition against exporting functions from object-oriented packages, but then technically it wouldn't be exporting it <b>from</b> anywhere since the function would be constructed by hand. Alternatively, it could work like this:</p>  <pre>    use Hash::AsObject 'deleter' =&gt; 'kill';
    $h = Hash::AsObject-&gt;new({'one' =&gt; 1, 'two' =&gt; 2});
    $h-&gt;kill('one');
    </pre> <p>But, again, what if the hash contained an element named 'kill'?</p> </li> <li>Define multiple classes in &quot;Hash/AsObject.pm&quot;? For example, there could be one package for read-only access to a hash, one for hashes that throw exceptions when accessors for non-existent keys are called, etc. But this is hard to do fully without (a) altering the underlying hash, or (b) defining methods besides AUTOLOAD. Hmmm...</li>
</ul> <h2>VERSION</h2>
<p>0.06</p> <h2>AUTHOR</h2>
<p>Paul Hoffman &lt;nkuitse AT cpan DOT org&gt;</p> <h2>CREDITS</h2>
<p>Andy Wardley for Template::Stash, which was my inspiration. Writing template code like this:</p>

<pre>    [% foo.bar.baz(qux) %]
</pre>
<p>Made me yearn to write Perl code like this:</p>

<pre>    foo-&gt;bar-&gt;baz($qux);
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007 Paul M. Hoffman. All rights reserved.</p>
<p>This program is free software; you can redistribute it and modify it under the same terms as Perl itself.</p>
