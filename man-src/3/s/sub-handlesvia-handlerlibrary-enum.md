---
title: "Sub::HandlesVia::HandlerLibrary::Enum(3)"
name: "sub-handlesvia-handlerlibrary-enum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-enum/"
description: "Sub::HandlesVia::HandlerLibrary::Enum – library of enum-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Enum – library of enum-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Enum';
    has status =&gt; (
      is =&gt; 'ro',
      isa =&gt; Enum[ 'pass', 'fail' ],
      handles_via =&gt; 'Enum',
      handles =&gt; {
        'is_pass'      =&gt; [ is     =&gt; 'pass' ],
        'is_fail'      =&gt; [ is     =&gt; 'fail' ],
        'assign_pass'  =&gt; [ assign =&gt; 'pass' ],
        'assign_fail'  =&gt; [ assign =&gt; 'fail' ],
      },
      default =&gt; sub { 'fail' },
    );
  }</code></pre><p>Or, using a shortcut:</p><pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Enum';
    has status =&gt; (
      is =&gt; 'ro',
      isa =&gt; Enum[ 'pass', 'fail' ],
      handles_via =&gt; 'Enum',
      handles =&gt; {
        'is_pass'      =&gt; 'is_pass',
        'is_fail'      =&gt; 'is_fail',
        'assign_pass'  =&gt; 'assign_pass',
        'assign_fail'  =&gt; 'assign_fail',
      },
      default =&gt; sub { 'fail' },
    );
  }
(Sub::HandlesVia::HandlerLibrary::Enum will split on "_".)</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2>
<p>This allows for delegation roughly compatible with MooseX::Enumeration and MooX::Enumeration, even though that's basically a renamed subset of Sub::HandlesVia::HandlerLibrary::String anyway.</p> <h3>is( $value )</h3>
<p>Returns a boolean indicating whether the enum is that value.</p>

<pre>  my $object = My::Class-&gt;new( status =&gt; 'pass' );
  say $object-&gt;is_pass(); ## ==&gt; true
  say $object-&gt;is_fail(); ## ==&gt; false
</pre> <h3>assign( $value )</h3>
<p>Sets the enum to the value.</p>

<pre>  my $object = My::Class-&gt;new( status =&gt; 'pass' );
  say $object-&gt;is_pass(); ## ==&gt; true
  say $object-&gt;is_fail(); ## ==&gt; false
  $object-&gt;assign_fail();
  say $object-&gt;is_pass(); ## ==&gt; false
  say $object-&gt;is_fail(); ## ==&gt; true
</pre> <h3>set( $value )</h3>
<p>An alias for &quot;assign&quot;.</p> <h2>TYPE CONSTRAINT SHORTCUT</h2>
<p>The Enum handler library also allows an &quot;enum&quot; shortcut in the attribute spec.</p>

<pre>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    has status =&gt; (
      is          =&gt; 'ro',
      enum        =&gt; [ 'pass', 'fail' ],
      handles_via =&gt; 'Enum',
      handles     =&gt; {
        'is_pass'      =&gt; [ is     =&gt; 'pass' ],
        'is_fail'      =&gt; [ is     =&gt; 'fail' ],
        'assign_pass'  =&gt; [ assign =&gt; 'pass' ],
        'assign_fail'  =&gt; [ assign =&gt; 'fail' ],
      },
      default     =&gt; sub { 'fail' },
    );
  }
</pre> <h2>SHORTCUT CONSTANTS</h2>
<p>This module provides some shortcut constants for indicating a list of delegations.</p>

<pre>  package My::Class {
    use Moo;
    use Types::Standard qw( Enum );
    use Sub::HandlesVia;
    use Sub::HandlesVia::HandlerLibrary::Enum qw( HandleIs );
    has status =&gt; (
      is          =&gt; 'ro',
      isa         =&gt; Enum[ 'pass', 'fail' ],
      handles_via =&gt; 'Enum',
      handles     =&gt; HandleIs,
      default     =&gt; sub { 'fail' },
    );
  }
</pre>
<p>Any of these shortcuts can be combined using the &quot; | &quot; operator.</p>

<pre>    has status =&gt; (
      is          =&gt; 'ro',
      isa         =&gt; Enum[ 'pass', 'fail' ],
      handles_via =&gt; 'Enum',
      handles     =&gt; HandleIs | HandleSet,
      default     =&gt; sub { 'fail' },
    );
</pre> <h3>&quot;HandleIs&quot;</h3>
<p>Creates delegations named like &quot;is_pass&quot; and &quot;is_fail&quot;.</p> <h3>&quot;HandleNamedIs&quot;</h3>
<p>Creates delegations named like &quot;status_is_pass&quot; and &quot;status_is_fail&quot;.</p> <h3>&quot;HandleSet&quot;</h3>
<p>Creates delegations named like &quot;set_pass&quot; and &quot;set_fail&quot;.</p> <h3>&quot;HandleNamedSet&quot;</h3>
<p>Creates delegations named like &quot;status_set_pass&quot; and &quot;status_set_fail&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
