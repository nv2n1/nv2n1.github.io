---
title: "Type::Tiny::Bitfield(3)"
name: "type-tiny-bitfield"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-bitfield/"
description: "Type::Tiny::Bitfield – bitfield/bitflag type constraints"
---

<p>Type::Tiny::Bitfield – bitfield/bitflag type constraints</p> <h2>SYNOPSIS</h2>
<p>Using Type::Tiny::Bitfield's export feature:</p><pre><code>  package LightSource {
    use Moo;
    
    use Type::Tiny::Bitfield LedSet =&gt; {
      RED   =&gt; 1,
      GREEN =&gt; 2,
      BLUE  =&gt; 4,
    };
    
    has leds =&gt; ( is =&gt; 'ro', isa =&gt; LedSet, default =&gt; 0, coerce =&gt; 1 );
    
    sub new_red {
      my $class = shift;
      return $class-&gt;new( leds =&gt; LEDSET_RED );
    }
    
    sub new_green {
      my $class = shift;
      return $class-&gt;new( leds =&gt; LEDSET_GREEN );
    }
    
    sub new_yellow {
      my $class = shift;
      return $class-&gt;new( leds =&gt; LEDSET_RED | LEDSET_GREEN );
    }
  }</code></pre><p>Using Type::Tiny::Bitfield's object-oriented interface:</p><pre><code>  package LightSource {
    use Moo;
    use Type::Tiny::Bitfield;
    
    my $LedSet = Type::Tiny::Bitfield-&gt;new(
      name   =&gt; 'LedSet',
      values =&gt; {
        RED   =&gt; 1,
        GREEN =&gt; 2,
        BLUE  =&gt; 4,
      },
      coercion =&gt; 1,
    );
    
    has leds =&gt; ( is =&gt; 'ro', isa =&gt; $LedSet, default =&gt; 0, coerce =&gt; 1 );
    
    sub new_red {
      my $class = shift;
      return $class-&gt;new( leds =&gt; $LedSet-&gt;RED );
    }
    
    sub new_green {
      my $class = shift;
      return $class-&gt;new( leds =&gt; $LedSet-&gt;GREEN );
    }
    
    sub new_yellow {
      my $class = shift;
      return $class-&gt;new( leds =&gt; $LedSet-&gt;coerce('red|green') );
    }
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Bitfield type constraints.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;values&quot;</dt> 
<dd>Hashref of bits allowed in the bitfield. Keys must be UPPER_SNAKE_CASE strings. Values must be positive integers which are powers of two. The same number cannot be used multiple times.</dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Parent is always <b>Types::Common::Numeric::PositiveOrZeroInt</b>, and cannot be passed to the constructor.</dd> 
<dt>&quot;coercion&quot;</dt> 
<dd>If &quot;coercion =&gt; 1&quot; is passed to the constructor, the type will have an automatic coercion from <b>Str</b>. Types built by the &quot;import&quot; method will always have &quot;coercion =&gt; 1&quot;. <p>In the SYNOPSIS example, the coercion from <b>Str</b> will accept strings like:</p>  <pre>  &quot;RED&quot;
  &quot;red&quot;
  &quot;Red Green&quot;
  &quot;Red+Blue&quot;
  &quot;blue | GREEN&quot;
  &quot;LEDSET_RED + LeDsEt_green&quot;
    </pre> </dd>
</dl> <h3>Methods</h3>
<p>This class uses &quot;AUTOLOAD&quot; to allow the names of each bit in the bitfield to be used as methods. These method names will always be UPPER_SNAKE_CASE.</p>
<p>For example, in the synopsis, &quot;LedSet-&gt;GREEN&quot; would return 2.</p>
<p>Other methods it provides:</p>
<dl> 
<dt>from_string( $str )</dt> 
<dd>Provides the standard coercion from a string, even if this type constraint doesn't have a coercion.</dd> 
<dt>to_string( $int )</dt> 
<dd>Does the reverse coercion.</dd> 
<dt>constant_names()</dt> 
<dd>This is a convenience to allow for:  <pre>  use base 'Exporter::Tiny';
  push our @EXPORT_OK, LineStyle-&gt;constant_names;
    </pre> </dd>
</dl> <h3>Exports</h3>
<p>Type::Tiny::Bitfield can be used as an exporter.</p>

<pre>  use Type::Tiny::Bitfield LedSet =&gt; {
    RED    =&gt; 1,
    GREEN  =&gt; 2,
    BLUE   =&gt; 4,
  };
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;LedSet&quot;</dt> 
 
<dt>is_LedSet( $value )</dt> 
 
<dt>assert_LedSet( $value )</dt> 
 
<dt>to_LedSet( $string )</dt> 
 
<dt>LedSet_to_Str( $value )</dt> 
 
<dt>&quot;LEDSET_RED&quot;</dt> 
 
<dt>&quot;LEDSET_GREEN&quot;</dt> 
 
<dt>&quot;LEDSET_BLUE&quot;</dt> 

</dl>
<p>Multiple bitfield types can be exported at once:</p>

<pre>  use Type::Tiny::Enum (
    LedSet     =&gt; { RED =&gt; 1, GREEN =&gt; 2, BLUE =&gt; 4 },
    LedPattern =&gt; { FLASHING =&gt; 1 },
  );
</pre> <h3>Overloading</h3>
<p>It is possible to combine two Bitfield types using the &quot;+&quot; operator.</p>

<pre>  use Type::Tiny::Enum (
    LedSet     =&gt; { RED =&gt; 1, GREEN =&gt; 2, BLUE =&gt; 4 },
    LedPattern =&gt; { FLASHING =&gt; 8 },
  );
  
  has leds =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; LedSet + LedPattern,
    default =&gt; 0,
    coerce  =&gt; 1
  );
</pre>
<p>This will allow values like &quot;11&quot; (LEDSET_RED|LEDSET_GREEN|LEDPATTERN_FLASHING).</p>
<p>An exception will be thrown if any of the names in the two types being combined conflict.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
