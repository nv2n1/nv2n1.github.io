---
title: "Sub::HandlesVia::HandlerLibrary::Number(3)"
name: "sub-handlesvia-handlerlibrary-number"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-number/"
description: "Sub::HandlesVia::HandlerLibrary::Number – library of number-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Number – library of number-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Num';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Num,
      handles_via =&gt; 'Number',
      handles =&gt; {
        'my_abs' =&gt; 'abs',
        'my_add' =&gt; 'add',
        'my_ceil' =&gt; 'ceil',
        'my_cmp' =&gt; 'cmp',
        'my_div' =&gt; 'div',
        'my_eq' =&gt; 'eq',
        'my_floor' =&gt; 'floor',
        'my_ge' =&gt; 'ge',
        'my_get' =&gt; 'get',
        'my_gt' =&gt; 'gt',
        'my_le' =&gt; 'le',
        'my_lt' =&gt; 'lt',
        'my_mod' =&gt; 'mod',
        'my_mul' =&gt; 'mul',
        'my_ne' =&gt; 'ne',
        'my_set' =&gt; 'set',
        'my_sub' =&gt; 'sub',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>abs()</h3>
<p>Finds the absolute value of the current number, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; -5 );
  $object-&gt;my_abs;
  say $object-&gt;attr; ## ==&gt; 5
</pre> <h3>add( $addend )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Adds a number to the existing number, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 4 );
  $object-&gt;my_add( 5 );
  say $object-&gt;attr; ## ==&gt; 9
</pre> <h3>ceil()</h3>
<p>Finds the ceiling of the current number, updating the attribute. Like &quot;ceil&quot; from builtin, but in-place.</p> <h3>cmp( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr &lt;=&gt; $num&quot;.</p> <h3>div( $divisor )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Divides the existing number by a number, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 6 );
  $object-&gt;my_div( 2 );
  say $object-&gt;attr; ## ==&gt; 3
</pre> <h3>eq( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr == $num&quot;.</p> <h3>floor()</h3>
<p>Finds the floor of the current number, updating the attribute. Like &quot;floor&quot; from builtin, but in-place.</p> <h3>ge( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr &gt;= $num&quot;.</p> <h3>get()</h3>
<p>Returns the current value of the number.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 4 );
  say $object-&gt;my_get; ## ==&gt; 4
</pre> <h3>gt( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr &gt; $num&quot;.</p> <h3>le( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr &lt;= $num&quot;.</p> <h3>lt( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr &lt; $num&quot;.</p> <h3>mod( $divisor )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Finds the current number modulo a divisor, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 5 );
  $object-&gt;my_mod( 2 );
  say $object-&gt;attr; ## ==&gt; 1
</pre> <h3>mul( $factor )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Multiplies the existing number by a number, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 2 );
  $object-&gt;my_mul( 5 );
  say $object-&gt;attr; ## ==&gt; 10
</pre> <h3>ne( $num )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Returns &quot;$object-&gt;attr != $num&quot;.</p> <h3>set( $value )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Sets the number to a new value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 4 );
  $object-&gt;my_set( 5 );
  say $object-&gt;attr; ## ==&gt; 5
</pre> <h3>sub( $subtrahend )</h3>
<p>Arguments: <b>Num</b>.</p>
<p>Subtracts a number from the existing number, updating the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 9 );
  $object-&gt;my_sub( 6 );
  say $object-&gt;attr; ## ==&gt; 3
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
