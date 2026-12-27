---
title: "base(3)"
name: "base"
section: "3"
letter: "b"
url: "/docs/linux/man/3-base/"
description: "base – Establish an ISA relationship with base classes at compile time"
---

<p>base – Establish an ISA relationship with base classes at compile time</p> <h2>SYNOPSIS</h2>
<pre><code>    package Baz;
    use base qw(Foo Bar);</code></pre><h2>DESCRIPTION</h2>
<p>Unless you are using the &quot;fields&quot; pragma, consider this module discouraged in favor of the lighter-weight &quot;parent&quot;.</p>
<p>Allows you to both load one or more modules, while setting up inheritance from those modules at the same time. Roughly similar in effect to</p>

<pre>    package Baz;
    BEGIN {
        require Foo;
        require Bar;
        push @ISA, qw(Foo Bar);
    }
</pre>
<p>When &quot;base&quot; tries to &quot;require&quot; a module, it will not die if it cannot find the module's file, but will die on any other error. After all this, should your base class be empty, containing no symbols, &quot;base&quot; will die. This is useful for inheriting from classes in the same file as yourself but where the filename does not match the base module name, like so:</p>

<pre>        # in Bar.pm
        package Foo;
        sub exclaim { &quot;I can have such a thing?!&quot; }
        package Bar;
        use base &quot;Foo&quot;;
</pre>
<p>There is no <i>Foo.pm</i>, but because &quot;Foo&quot; defines a symbol (the &quot;exclaim&quot; subroutine), &quot;base&quot; will not die when the &quot;require&quot; fails to load <i>Foo.pm</i>.</p>
<p>&quot;base&quot; will also initialize the fields if one of the base classes has it. Multiple inheritance of fields is <b>NOT</b> supported, if two or more base classes each have inheritable fields the 'base' pragma will croak. See fields for a description of this feature.</p>
<p>The base class' &quot;import&quot; method is <b>not</b> called.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Base class package &quot;%s&quot; is empty.</dt> 
<dd>base.pm was unable to require the base package, because it was not found in your path.</dd> 
<dt>Class 'Foo' tried to inherit from itself</dt> 
<dd>Attempting to inherit from yourself generates a warning.  <pre>    package Foo;
    use base 'Foo';
    </pre> </dd>
</dl> <h2>HISTORY</h2>
<p>This module was introduced with Perl 5.004_04.</p> <h2>CAVEATS</h2>
<p>Due to the limitations of the implementation, you must use base <i>before</i> you declare any of your own fields.</p> <h2>SEE ALSO</h2>
<p>fields</p>
