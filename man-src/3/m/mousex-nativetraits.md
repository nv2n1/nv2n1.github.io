---
title: "MouseX::NativeTraits(3)"
name: "mousex-nativetraits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits/"
description: "MouseX::NativeTraits – Extend your attribute interfaces for Mouse"
---

<p>MouseX::NativeTraits – Extend your attribute interfaces for Mouse</p> <h2>VERSION</h2>
<p>This document describes MouseX::NativeTraits version 1.09.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Mouse;
    has mapping =&gt; (
        traits    =&gt; ['Hash'],
        is        =&gt; 'rw',
        isa       =&gt; 'HashRef[Str]',
        default   =&gt; sub { +{} },
        handles   =&gt; {
            exists_in_mapping =&gt; 'exists',
            ids_in_mapping    =&gt; 'keys',
            get_mapping       =&gt; 'get',
            set_mapping       =&gt; 'set',
            set_quantity      =&gt; [ set =&gt; 'quantity' ],
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>While Mouse attributes provide a way to name your accessors, readers, writers, clearers and predicates, MouseX::NativeTraits provides commonly used attribute helper methods for more specific types of data.</p>
<p>As seen in the &quot;SYNOPSIS&quot;, you specify the data structure via the &quot;traits&quot; parameter. These traits will be loaded automatically, so you need not load MouseX::NativeTraits explicitly.</p>
<p>This extension is compatible with Moose native traits, although it is not a part of Mouse core.</p> <h2>PARAMETERS</h2> <h3>handles</h3>
<p>This is like &quot;handles&quot; in &quot;has&quot; in Mouse, but only HASH references are allowed. Keys are method names that you want installed locally, and values are methods from the method providers (below). Currying with delegated methods works normally for &quot;handles&quot;.</p> <h2>NATIVE TRAITS</h2> <h3>Array</h3>
<p>Common methods for array references.</p>

<pre>    has 'queue' =&gt; (
       traits     =&gt; ['Array'],
       is         =&gt; 'ro',
       isa        =&gt; 'ArrayRef[Str]',
       default    =&gt; sub { [] },
       handles    =&gt; {
           add_item  =&gt; 'push',
           next_item =&gt; 'shift',
       }
    );
</pre>
<p>See MouseX::NativeTraits::ArrayRef.</p> <h3>Hash</h3>
<p>Common methods for hash references.</p>

<pre>    has 'options' =&gt; (
        traits    =&gt; ['Hash'],
        is        =&gt; 'ro',
        isa       =&gt; 'HashRef[Str]',
        default   =&gt; sub { {} },
        handles   =&gt; {
            set_option =&gt; 'set',
            get_option =&gt; 'get',
            has_option =&gt; 'exists',
        }
    );
</pre>
<p>See MouseX::NativeTraits::HashRef.</p> <h3>Code</h3>
<p>Common methods for code references.</p>

<pre>    has 'callback' =&gt; (
       traits     =&gt; ['Code'],
       is         =&gt; 'ro',
       isa        =&gt; 'CodeRef',
       default    =&gt; sub { sub { 'called' } },
       handles    =&gt; {
           call =&gt; 'execute',
       }
    );
</pre>
<p>See MouseX::NativeTraits::CodeRef.</p> <h3>Bool</h3>
<p>Common methods for boolean values.</p>

<pre>    has 'is_lit' =&gt; (
        traits    =&gt; ['Bool'],
        is        =&gt; 'rw',
        isa       =&gt; 'Bool',
        default   =&gt; 0,
        handles   =&gt; {
            illuminate  =&gt; 'set',
            darken      =&gt; 'unset',
            flip_switch =&gt; 'toggle',
            is_dark     =&gt; 'not',
        }
    );
</pre>
<p>See MouseX::NativeTraits::Bool.</p> <h3>String</h3>
<p>Common methods for string operations.</p>

<pre>    has text =&gt; (
        traits    =&gt; ['String'],
        is        =&gt; 'rw',
        isa       =&gt; 'Str',
        default   =&gt; q{},
        handles   =&gt; {
            add_text     =&gt; 'append',
            replace_text =&gt; 'replace', # or replace_globally
        }
    );
</pre>
<p>See MouseX::NativeTraits::Str.</p> <h3>Number</h3>
<p>Common numerical operations.</p>

<pre>    has value =&gt; (
        traits    =&gt; ['Number'],
        is        =&gt; 'ro',
        isa       =&gt; 'Int',
        default   =&gt; 5,
        handles   =&gt; {
            set =&gt; 'set',
            add =&gt; 'add',
            sub =&gt; 'sub',
            mul =&gt; 'mul',
            div =&gt; 'div',
            mod =&gt; 'mod',
            abs =&gt; 'abs',
        }
    );
</pre>
<p>See MouseX::NativeTraits::Num.</p> <h3>Counter</h3>
<p>Methods for incrementing and decrementing a counter attribute.</p>

<pre>    has counter =&gt; (
        traits    =&gt; ['Counter'],
        is        =&gt; 'ro',
        isa       =&gt; 'Num',
        default   =&gt; 0,
        handles   =&gt; {
            inc_counter   =&gt; 'inc',
            dec_counter   =&gt; 'dec',
            reset_counter =&gt; 'reset',
        }
    );
</pre>
<p>See MouseX::NativeTraits::Counter.</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.6.2 or later.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>MouseX::AttributeHelpers</p>
<p>Moose</p>
<p>Moose::Meta::Attribute::Native</p>
<p>MooseX::AttributeHelpers</p> <h2>AUTHORS</h2>
<p>Goro Fuji (gfx) &lt;gfuji(at)cpan.org&gt;</p>
<p>This module is based on Moose native traits written by Stevan Little and others.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010, Goro Fuji (gfx), mostly based on Moose, which is (c) Infinity Interactive, Inc (&lt;http://www.iinteractive.com&gt;).</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic for details.</p>
