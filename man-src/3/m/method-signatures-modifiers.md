---
title: "Method::Signatures::Modifiers(3)"
name: "method-signatures-modifiers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-method-signatures-modifiers/"
description: "Method::Signatures::Modifiers – use Method::Signatures from within MooseX::Declare"
---

<p>Method::Signatures::Modifiers – use Method::Signatures from within MooseX::Declare</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Declare;
    use Method::Signatures::Modifiers;
    class Foo
    {
        method bar (Int $thing) {
            # this method is declared with Method::Signatures instead of MooseX::Method::Signatures
        }
    }
    # -- OR --
    use MooseX::Declare;
    class My::Declare extends MooseX::Declare
    {
        use Method::Signatures::Modifiers;
    }
    # ... later ...
    use My::Declare;
    class Fizz
    {
        method baz (Int $thing) {
            # this method also declared with Method::Signatures instead of MooseX::Method::Signatures
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Allows you to use Method::Signatures from within MooseX::Declare, both for the &quot;method&quot; keyword and also for any method modifiers (&quot;before&quot;, &quot;after&quot;, &quot;around&quot;, &quot;override&quot;, and &quot;augment&quot;). Typically method signatures within MooseX::Declare are provided by MooseX::Method::Signatures. Using Method::Signatures instead provides several advantages:</p>
<ul> <li>MooseX::Method::Signatures has a known bug with Perl 5.12.x which does not plague Method::Signatures.</li> <li>Method::Signatures may provide substantially better performance when calling methods, depending on your circumstances.</li> <li>Method::Signatures error messages are somewhat easier to read (and can be overridden more easily).</li>
</ul>
<p>However, Method::Signatures cannot be considered a drop-in replacement for MooseX::Method::Signatures. Specifically, the following features of MooseX::Method::Signatures are not available to you (or work differently) if you substitute Method::Signatures:</p>
<p><i>Types for Invocants</i></p>
<p>MooseX::Method::Signatures allows code such as this:</p>

<pre>    method foo (ClassName $class: Int $bar) {
    }
</pre>
<p>Method::Signatures does not allow you to specify a type for the invocant, so your code would change to:</p>

<pre>    method foo ($class: Int $bar) {
    }
</pre>
<p><i>Parameter Aliasing (Labels)</i></p>
<p>MooseX::Method::Signatures allows code like this:</p>

<pre>    # call this as $obj-&gt;foo(bar =&gt; $baz)
    method foo (Int :bar($baz)) {
    }
</pre>
<p>This feature is not currently planned for Method::Signatures.</p>
<p><i>Placeholders</i></p>
<p>MooseX::Method::Signatures allows code like this:</p>

<pre>    method foo (Int $bar, $, Int $baz) {
        # second parameter not available as a variable here
    }
</pre>
<p>This feature is not currently planned for Method::Signatures.</p>
<p>Note that, if the parameter you want to ignore is at the end:</p>

<pre>    method foo (Int $bar, Int $baz, $) {
        # third parameter not available as a variable here
    }
</pre>
<p>then you could write that in Method::Signatures using the &quot;yada yada&quot; pseudo-parameter:</p>

<pre>    method foo (Int $bar, Int $baz, ...) {
        # third (or greater) parameter(s) not available here
    }
</pre>
<p><i>Traits</i></p>
<p>In MooseX::Method::Signatures, &quot;does&quot; is a synonym for &quot;is&quot;. Method::Signatures does not honor this.</p>
<p>Method::Signatures supports several traits that MooseX::Method::Signatures does not.</p>
<p>MooseX::Method::Signatures supports the &quot;coerce&quot; trait. Method::Signatures does not currently support this, although it is a planned feature for a future release, potentially using the &quot;does coerce&quot; syntax.</p> <h2>BUGS, CAVEATS and NOTES</h2>
<p>Note that although this module causes all calls to MooseX::Method::Signatures from within MooseX::Declare to be completely <i>replaced</i> by calls to Method::Signatures (or calls to Method::Signatures::Modifiers), MooseX::Method::Signatures is still <i>loaded</i> by MooseX::Declare. It's just never used.</p>
<p>The &quot;compile_at_BEGIN&quot; flag to Method::Signatures is ignored by Method::Signatures::Modifiers. This is because parsing at compile-time can cause method modifiers to be added before the methods they are modifying are composed into the Moose classes. Parsing of methods at run-time is compatible with MooseX::Method::Signatures.</p> <h2>THANKS</h2>
<p>This code was written by Buddy Burden (barefootcoder).</p>
<p>The import code for replacing MooseX::Method::Signatures is based on a suggestion from Nick Perez.</p> <h2>LICENSE</h2>
<p>Copyright 2011 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p> <h2>SEE ALSO</h2>
<p>MooseX::Declare, Method::Signatures, MooseX::Method::Signatures.</p>
