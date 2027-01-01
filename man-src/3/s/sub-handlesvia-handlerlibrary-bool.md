---
title: "Sub::HandlesVia::HandlerLibrary::Bool(3)"
name: "sub-handlesvia-handlerlibrary-bool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-bool/"
description: "Sub::HandlesVia::HandlerLibrary::Bool – library of bool-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Bool – library of bool-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Bool';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Bool,
      handles_via =&gt; 'Bool',
      handles =&gt; {
        'my_not' =&gt; 'not',
        'my_reset' =&gt; 'reset',
        'my_set' =&gt; 'set',
        'my_toggle' =&gt; 'toggle',
        'my_unset' =&gt; 'unset',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>not()</h3>
<p>Returns the opposite value of the boolean.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 1 );
  say $object-&gt;my_not(); ## ==&gt; false
</pre> <h3>reset()</h3>
<p>Sets the boolean to its default value, or false if it has no default.</p> <h3>set()</h3>
<p>Sets the value of the boolean to true.</p>

<pre>  my $object = My::Class-&gt;new();
  $object-&gt;my_set();
  say $object-&gt;attr; ## ==&gt; true
</pre> <h3>toggle()</h3>
<p>Toggles the truth value of the boolean.</p>

<pre>  my $object = My::Class-&gt;new();
  $object-&gt;my_toggle();
  say $object-&gt;attr; ## ==&gt; true
  $object-&gt;my_toggle();
  say $object-&gt;attr; ## ==&gt; false
</pre> <h3>unset()</h3>
<p>Sets the value of the boolean to false.</p>

<pre>  my $object = My::Class-&gt;new();
  $object-&gt;my_unset();
  say $object-&gt;attr; ## ==&gt; false
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
