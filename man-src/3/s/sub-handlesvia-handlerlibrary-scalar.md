---
title: "Sub::HandlesVia::HandlerLibrary::Scalar(3)"
name: "sub-handlesvia-handlerlibrary-scalar"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-scalar/"
description: "Sub::HandlesVia::HandlerLibrary::Scalar – library of scalar-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Scalar – library of scalar-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Any';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Any,
      handles_via =&gt; 'Scalar',
      handles =&gt; {
        'my_get' =&gt; 'get',
        'my_make_getter' =&gt; 'make_getter',
        'my_make_setter' =&gt; 'make_setter',
        'my_scalar_reference' =&gt; 'scalar_reference',
        'my_set' =&gt; 'set',
        'my_stringify' =&gt; 'stringify',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>get()</h3>
<p>Gets the current value of the scalar.</p> <h3>make_getter()</h3>
<p>Returns a getter coderef.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 10 );
  my $getter = $object-&gt;my_make_getter;
  $object-&gt;_set_attr( 11 );
  say $getter-&gt;(); ## ==&gt; 11
</pre> <h3>make_setter()</h3>
<p>Returns a setter coderef.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 10 );
  my $setter = $object-&gt;my_make_setter;
  $setter-&gt;( 11 );
  say $object-&gt;attr; ## ==&gt; 11
</pre> <h3>scalar_reference()</h3>
<p>Returns a scalar reference to the attribute value's slot within its object.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 10 );
  my $ref = $object-&gt;my_scalar_reference;
  $$ref++;
  say $object-&gt;attr; ## ==&gt; 11
</pre> <h3>set( $value )</h3>
<p>Sets the scalar to a new value.</p> <h3>stringify()</h3>
<p>Gets the current value of the scalar, but as a string.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
