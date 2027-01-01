---
title: "Type::Tiny::Manual::UsingWithClassTiny(3)"
name: "type-tiny-manual-usingwithclasstiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithclasstiny/"
description: "Type::Tiny::Manual::UsingWithClassTiny – use of Type::Tiny with Class::Tiny"
---

<p>Type::Tiny::Manual::UsingWithClassTiny – use of Type::Tiny with Class::Tiny</p> <h2>MANUAL</h2>
<p>Class::Tiny is an even-smaller-than-Moo class builder.</p>
<p>Let's translate the classic Horse class from Moo to Class::Tiny.</p>
<p>Moo:</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef );
    use namespace::autoclean;
    
    has name       =&gt; ( is =&gt; 'ro', isa =&gt; Str, required =&gt; 1 );
    has gender     =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has age        =&gt; ( is =&gt; 'rw', isa =&gt; Num );
    has children   =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; ArrayRef,
      default  =&gt; sub { return [] },
    );
  }
</pre>
<p>Class::Tiny:</p>

<pre>  package Horse {
    use Class::Tiny qw( gender age ), {
      name     =&gt; sub { die &quot;name is required&quot;; },
      children =&gt; sub { return [] },
    };
    use Types::Standard qw( Str Num ArrayRef Dict Optional Slurpy Any Object );
    use Type::Params qw( signature_for );
    use namespace::autoclean;
    
    # type checks
    signature_for BUILD =&gt; (
      method =&gt; Object,
      named  =&gt; [
        name       =&gt; Str,
        gender     =&gt; Optional[Str],
        age        =&gt; Optional[Num],
        children   =&gt; Optional[ArrayRef],
        ()         =&gt; Slurpy[Any],
      ],
      fallback =&gt; 1,
    );
    signature_for [ 'name', 'gender', 'children' ] =&gt; (
      method     =&gt; Object,
      positional =&gt; [],
    );
    signature_for age =&gt; (
      method     =&gt; Object,
      positional =&gt; [ Optional[Num] ],
    );
  }
</pre>
<p>What's going on here?</p>
<p>Well, Class::Tiny, after it has built a new object, will do this:</p>

<pre>  $self-&gt;BUILD($args);
</pre>
<p>(Technically, it calls &quot;BUILD&quot; not just for the current class, but for all parent classes too.) We can hook onto this in order to check type constraints for the constructor.</p>
<p>We use &quot;signature_for&quot; from Type::Params to wrap the original &quot;BUILD&quot; method (which doesn't exist, so &quot;fallback =&gt; 1&quot; will just assume an empty sub) with a type check for its arguments. The type check is just a <b>Dict</b> that checks the class's required and optional attributes and includes <b>Slurpy[Any]</b> at the end to be flexible for subclasses adding new attributes.</p>
<p>Then we wrap the &quot;name&quot;, &quot;gender&quot;, and &quot;children&quot; methods with checks to make sure they're only being called as getters, and we wrap &quot;age&quot;, allowing it to be called as a setter with a <b>Num</b>.</p>
<p>There are also a couple of CPAN modules that can help you out.</p> <h3>Class::Tiny::ConstrainedAccessor</h3>
<p>Class::Tiny::ConstrainedAccessor creates a &quot;BUILD&quot; and accessors that enforce Type::Tiny constraints. Attribute types are passed to Class::Tiny::ConstrainedAccessor; attribute defaults are passed to Class::Tiny.</p>

<pre>  package Horse {
    use Types::Standard qw( Str Num ArrayRef );
    use Class::Tiny::ConstrainedAccessor {
      name     =&gt; Str,
      gender   =&gt; Str,
      age      =&gt; Num,
      children =&gt; ArrayRef,
    };
    use Class::Tiny qw( gender age ), {
      name     =&gt; sub { die &quot;name is required&quot;; },
      children =&gt; sub { return [] },
    };
  }
</pre> <h3>Class::Tiny::Antlers</h3>
<p>Class::Tiny::Antlers provides Moose-like syntax for Class::Tiny, including support for &quot;isa&quot;. You do not also need to use Class::Tiny itself.</p>

<pre>  package Horse {
    use Class::Tiny::Antlers qw(has);
    use Types::Standard qw( Str Num ArrayRef );
    use namespace::autoclean;
    
    has name       =&gt; (
      is        =&gt; 'ro',
      isa       =&gt; Str,
      default   =&gt; sub { die &quot;name is required&quot; },
    );
    has gender     =&gt; ( is =&gt; 'ro',    isa =&gt; Str );
    has age        =&gt; ( is =&gt; 'rw',    isa =&gt; Num );
    has children   =&gt; (
      is        =&gt; 'ro',
      isa       =&gt; ArrayRef,
      default   =&gt; sub { return [] },
    );
  }
</pre> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithOther <p>Using Type::Tiny with Class::InsideOut, Params::Check, and Object::Accessor.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
