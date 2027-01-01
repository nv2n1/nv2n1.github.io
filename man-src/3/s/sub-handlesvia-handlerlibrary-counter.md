---
title: "Sub::HandlesVia::HandlerLibrary::Counter(3)"
name: "sub-handlesvia-handlerlibrary-counter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-counter/"
description: "Sub::HandlesVia::HandlerLibrary::Counter – library of counter-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Counter – library of counter-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Int';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Int,
      handles_via =&gt; 'Counter',
      handles =&gt; {
        'my_dec' =&gt; 'dec',
        'my_inc' =&gt; 'inc',
        'my_reset' =&gt; 'reset',
        'my_set' =&gt; 'set',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>dec( $amount? )</h3>
<p>Arguments: <b>Optional[Int]</b>.</p>
<p>Decrements the counter by $amount, or by 1 if no value is given.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 10 );
  $object-&gt;my_dec;
  $object-&gt;my_dec;
  say $object-&gt;attr; ## ==&gt; 8
  $object-&gt;my_dec( 5 );
  say $object-&gt;attr; ## ==&gt; 3
</pre> <h3>inc( $amount? )</h3>
<p>Arguments: <b>Optional[Int]</b>.</p>
<p>Increments the counter by $amount, or by 1 if no value is given.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 0 );
  $object-&gt;my_inc;
  $object-&gt;my_inc;
  say $object-&gt;attr; ## ==&gt; 2
  $object-&gt;my_inc( 3 );
  say $object-&gt;attr; ## ==&gt; 5
</pre> <h3>reset()</h3>
<p>Sets the counter to its default value, or 0 if it has no default.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 10 );
  $object-&gt;my_reset;
  say $object-&gt;attr; ## ==&gt; 0
</pre> <h3>set( $value )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Sets the counter to the given value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 0 );
  $object-&gt;my_set( 5 );
  say $object-&gt;attr; ## ==&gt; 5
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
